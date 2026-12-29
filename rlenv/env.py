"""A reset/step environment over the sqlglot coding tasks.

One episode = one task in one fresh, network-less container started from the task image.
An action is one shell command. The episode ends when the agent submits a patch (the same
submission command the benchmark harness uses) or when a limit is reached. On submission the patch
is graded by the benchmark's own grader in a second fresh container and the configured reward
(`rlenv.rewards`) is returned. Rewards are terminal: every non-final step returns 0.

    env = SQLGlotEnv(reward_type="graded_score", max_steps=40)
    obs, info = env.reset(task_id="sqlglot__pr9088")
    while True:
        obs, reward, terminated, truncated, info = env.step(policy(obs["text"]))
        if terminated or truncated:
            break
    env.export_trajectory("episode.jsonl")
    env.close()

What is shared with the benchmark harness (bench/round.py + mini-swe-agent): the task images, the
container limits, the command supervisor and its 180 s deadline, the observation text format, the
submission rule and the grader. What differs: the harness counts model calls (one call may hold
several commands) while this environment counts commands, and the harness sends its own long
instruction prompt, which `harness_prompt()` reproduces when PyYAML and Jinja2 are installed.

Requires Docker and the task image (see `ensure_image`). Hidden tests and the reference patch never
enter the agent's container.
"""
from __future__ import annotations

import base64
import json
import random
import shlex
import subprocess
import sys
import tempfile
import time
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "eval"))
import evaluate as ev  # noqa: E402  (the benchmark grader)

from . import rewards as rw  # noqa: E402
from . import trajectory as tj  # noqa: E402

SUBMIT_MARKER = "COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT"
SUBMIT_COMMAND = f"echo {SUBMIT_MARKER} && cat patch.txt"
CONTAINER_ENV = {"PAGER": "cat", "MANPAGER": "cat", "LESS": "-R", "PIP_PROGRESS_BAR": "off", "TQDM_DISABLE": "1"}
_SUPERVISOR = base64.b64encode((ROOT / "bench" / "command_supervisor.py").read_bytes().replace(b"\r\n", b"\n")).decode()


def supervised_command(command: str, timeout: float) -> str:
    """Same wrapper as bench/mini_swebench_live.py: own process group, killed at the deadline and on exit."""
    loader = f"import base64; exec(compile(base64.b64decode({_SUPERVISOR!r}), '<command_supervisor>', 'exec'))"
    return shlex.join(["python", "-c", loader, json.dumps({"command": command, "timeout": timeout})])


def render_observation(output: str, returncode: int) -> str:
    """Observation text in the harness format (bench/configs/sqlglot.yaml, observation_template)."""
    head = f"<returncode>{returncode}</returncode>\n"
    if len(output) < 10000:
        return head + f"<output>\n{output}</output>"
    return (head + "<warning>\nThe output of your last command was too long.\n"
            "Please try a different command that produces less output.\n</warning>\n"
            f"<output_head>\n{output[:5000]}\n</output_head>\n<elided_chars>\n{len(output) - 10000} characters elided\n</elided_chars>\n"
            f"<output_tail>\n{output[-5000:]}\n</output_tail>")


def submission_of(output: str, returncode: int) -> str | None:
    """The submitted patch if this command output is a submission, else None (mini-swe-agent's rule:
    the first non-blank line is the marker and the command succeeded)."""
    lines = output.lstrip().splitlines(keepends=True)
    if lines and lines[0].strip() == SUBMIT_MARKER and returncode == 0:
        return "".join(lines[1:])
    return None


def load_tasks() -> dict[str, dict]:
    """The 100 benchmark tasks: id -> {kind, tier, group, image, prompt}."""
    manifest = json.loads((ROOT / "submission" / "tasks" / "manifest.json").read_text(encoding="utf-8"))
    out = {}
    for t in manifest["tasks"]:
        tier = "composite" if t["kind"] != "single_pr" else ("hard" if t.get("tier") == "hard" else "normal")
        out[t["task_id"]] = {"task_id": t["task_id"], "kind": t["kind"], "tier": tier, "group": t["group"],
                             "n_member_prs": t.get("n_member_prs", 1), "image": t["environment"]["task_image"],
                             "prompt_file": t["prompt_file"]}
    return out


def harness_prompt(task_text: str) -> str | None:
    """The full first user message of the benchmark harness, or None if PyYAML/Jinja2 are missing."""
    try:
        import jinja2
        import yaml
    except ImportError:
        return None
    cfg = yaml.safe_load((ROOT / "bench" / "configs" / "sqlglot.yaml").read_text(encoding="utf-8"))
    return jinja2.Template(cfg["agent"]["instance_template"], undefined=jinja2.StrictUndefined).render(task=task_text)


def ensure_image(task_id: str, repo_dir: str | Path = ROOT / ".cache" / "sqlglot") -> str:
    """Build the base and task image if the task image is missing (needs a clone of tobymao/sqlglot). Linux/WSL only."""
    tasks = load_tasks()
    image = tasks[task_id]["image"]
    if subprocess.run(["docker", "image", "inspect", image], capture_output=True).returncode == 0:
        return image
    inst = json.loads((ROOT / "tasks" / "instances" / f"{task_id}.json").read_text(encoding="utf-8"))
    if subprocess.run(["docker", "image", "inspect", inst["base_image"]], capture_output=True).returncode != 0:
        subprocess.run(["bash", str(ROOT / "scripts" / "build_base.sh")] + (["legacy"] if inst["base_image"].endswith("-legacy") else []),
                       check=True, capture_output=True)
    sel = ["--window", *task_id.split("__w")[1].split("_")] if "__w" in task_id else ["--pr", task_id.split("__pr")[1]]
    subprocess.run([sys.executable, str(ROOT / "tasks" / "build_task.py"), "--repo-dir", str(repo_dir), *sel, "--image-only"],
                   check=True, capture_output=True, cwd=ROOT)
    return image


class SQLGlotEnv:
    def __init__(self, reward_type: str = "graded_score", max_steps: int = 40, wall_time: float = 900,
                 command_timeout: float = 180, lam: float = 1.0, cpus: str = "1", memory: str = "3g",
                 eval_workers: int = 2, eval_cpus: str | None = "2", eval_memory: str | None = "4g",
                 eval_timeout: int = ev.DEFAULT_TIMEOUT, work_dir: str | Path | None = None, seed: int | None = None,
                 container_seconds: int | None = None):
        if reward_type not in rw.REWARD_TYPES:
            raise ValueError(f"unknown reward type {reward_type!r}; choose one of {rw.REWARD_TYPES}")
        self.reward_type, self.lam = reward_type, lam
        self.max_steps, self.wall_time, self.command_timeout = max_steps, wall_time, command_timeout
        self.cpus, self.memory = cpus, memory
        self.container_seconds = container_seconds if container_seconds is not None else int(wall_time + 3600)
        self.eval = {"workers": eval_workers, "cpus": eval_cpus, "memory": eval_memory, "timeout": eval_timeout}
        self.work_dir = Path(work_dir) if work_dir else Path(tempfile.mkdtemp(prefix="rlenv_"))
        self.tasks = load_tasks()
        self.rng = random.Random(seed)
        self.container: str | None = None
        self.task_id: str | None = None
        self.episode: tj.Episode | None = None
        self.last_patch: str | None = None
        self.done = True

    # ------------------------------------------------------------------ task sampling
    def sample_task(self, tier: str | None = None, kind: str | None = None, *, split: str | None = None,
                    mode: str = "uniform") -> str:
        """A task id drawn with this environment's seeded generator.

        tier:  'normal' | 'hard' | 'composite'      kind: 'single_pr' | 'composite'
        split: 'train' | 'held_out' (rlenv/splits/policy_split_v1.json), or None for all 100 tasks
        mode:  'uniform'     every task of the pool equally likely
               'stratified'  a tier is drawn first, then a task within it (tiers equally likely)
               'difficulty'  experimental: weight p(1-p) from recorded solve rates (rlenv/sampling.py);
                             only allowed with split='train', so held-out outcomes never steer sampling
        """
        pool = sorted(t for t, v in self.tasks.items() if (tier is None or v["tier"] == tier) and (kind is None or v["kind"] == kind))
        if split is not None:
            from .split import load_split
            sp = load_split()
            if split not in ("train", "held_out"):
                raise ValueError("split must be 'train', 'held_out' or None")
            members = set(sp[split])
            pool = [t for t in pool if t in members]
        if not pool:
            raise ValueError(f"no task with tier={tier!r} kind={kind!r} split={split!r}")
        if mode == "uniform":
            return self.rng.choice(pool)
        if mode == "stratified":
            tiers = sorted({self.tasks[t]["tier"] for t in pool})
            chosen = self.rng.choice(tiers)
            return self.rng.choice([t for t in pool if self.tasks[t]["tier"] == chosen])
        if mode == "difficulty":
            if split != "train":
                raise ValueError("difficulty-weighted sampling is only allowed with split='train'")
            from .sampling import difficulty_weights
            w = difficulty_weights(pool)
            return self.rng.choices(pool, weights=[w[t] for t in pool], k=1)[0]
        raise ValueError("mode must be 'uniform', 'stratified' or 'difficulty'")

    # ------------------------------------------------------------------ episode
    def reset(self, task_id: str | None = None, *, tier: str | None = None) -> tuple[dict, dict]:
        self.close()
        task_id = task_id or self.sample_task(tier)
        if task_id not in self.tasks:
            raise KeyError(f"unknown task {task_id}")
        task = self.tasks[task_id]
        prompt = (ROOT / task["prompt_file"]).read_text(encoding="utf-8").strip()
        name = f"rlenv-{uuid.uuid4().hex[:10]}"
        env_args = [a for k, v in CONTAINER_ENV.items() for a in ("-e", f"{k}={v}")]
        p = subprocess.run(["docker", "run", "-d", "--rm", "--name", name, "--network", "none", "--cpus", str(self.cpus),
                            "--memory", self.memory, "--pids-limit", "1024", "-w", "/testbed", *env_args, task["image"],
                            "sleep", str(self.container_seconds)], capture_output=True, text=True)
        if p.returncode != 0:
            raise RuntimeError(f"could not start the task container for {task_id}: {p.stderr.strip()[-400:]}")
        self.container, self.task_id, self.done = name, task_id, False
        self.t0, self.steps = time.time(), 0
        info = {"task_id": task_id, "tier": task["tier"], "kind": task["kind"], "image": task["image"],
                "reward_type": self.reward_type, "max_steps": self.max_steps, "wall_time": self.wall_time,
                "command_timeout": self.command_timeout, "submit_command": SUBMIT_COMMAND,
                "submission_rule": "write the patch with `git diff -- <files> > patch.txt`, then run the submit command on its own"}
        obs = {"text": prompt, "task_id": task_id}
        self.episode = tj.Episode(task_id=task_id, reward_type=self.reward_type, info=info, observation=prompt)
        return obs, info

    def _exec(self, command: str, supervised: bool = True, timeout: float | None = None) -> tuple[str, int, float, str]:
        """Run one command in the task container. Returns (output, return code, seconds, exception text).

        supervised=False runs `command` as given, with `timeout` as the host-side deadline; it is for a
        caller that has already wrapped the command in the supervisor (rlenv.harness_adapter).
        """
        t = time.time()
        env_args = [a for k, v in CONTAINER_ENV.items() for a in ("-e", f"{k}={v}")]
        inner = supervised_command(command, self.command_timeout) if supervised else command
        deadline = self.command_timeout + 15 if supervised else (timeout or self.command_timeout)
        cmd = ["docker", "exec", "-w", "/testbed", *env_args, self.container, "bash", "-c", inner]
        exc = ""
        try:
            p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=deadline)
            out, code = p.stdout.decode("utf-8", errors="replace"), p.returncode
        except subprocess.TimeoutExpired as e:
            out = (e.stdout or b"").decode("utf-8", errors="replace")
            if supervised:
                out, code = out + "\n[host deadline reached]", 124
            else:   # same shape as mini-swe-agent's DockerEnvironment on a host-side timeout
                code, exc = -1, f"An error occurred while executing the command: {e}"
        return out, code, time.time() - t, exc

    def step(self, action: str, *, supervised: bool = True, timeout: float | None = None,
             grade: bool = True) -> tuple[dict, float | None, bool, bool, dict]:
        """Run one shell command. With grade=False a submission ends the episode without grading
        (reward None); the caller grades `last_patch` itself (used by the harness adapter)."""
        if self.done or not self.container:
            raise RuntimeError("the episode is over; call reset()")
        if time.time() - self.t0 >= self.wall_time:
            return self._truncate("wall_time", action)
        output, code, seconds, exc = self._exec(action, supervised, timeout)
        self.steps += 1
        text = render_observation(output, code)
        obs = {"text": text, "output": output, "returncode": code, "task_id": self.task_id, "exception_info": exc}
        patch = submission_of(output, code)
        if patch is not None:
            self.last_patch = patch
            if grade:
                reward, info = self.evaluate(patch)
            else:
                reward, info = None, {"graded": False, "patch_bytes": len(patch),
                                      "note": "submitted; graded by the caller with the benchmark grader"}
            info["stop_reason"] = "submitted"
            self.episode.add_step(action, text, code, reward, True, False, seconds)
            self._finish(info)
            return obs, reward, True, False, info
        if self.steps >= self.max_steps:
            self.episode.add_step(action, text, code, 0.0, False, True, seconds)
            return self._truncate("step_limit", None, obs)
        self.episode.add_step(action, text, code, 0.0, False, False, seconds)
        return obs, 0.0, False, False, {"steps": self.steps, "elapsed": round(time.time() - self.t0, 1)}

    def _truncate(self, reason: str, action: str | None, obs: dict | None = None):
        """A limit ended the episode without a submission: reward 0, nothing is graded (as in the harness)."""
        obs = obs or {"text": f"[{reason} reached; the command was not run]", "output": "", "returncode": None, "task_id": self.task_id}
        if action is not None:
            self.episode.add_step(action, obs["text"], None, 0.0, False, True, 0.0)
        info = {"stop_reason": reason, "category": "no_submission", "resolved": False,
                "rewards": {t: (0.0 if t != "requirement" or rw.requirements_of(self.task_id) else None) for t in rw.REWARD_TYPES}}
        self._finish(info)
        return obs, 0.0, False, True, info

    def end_episode(self, reason: str = "ended_by_caller") -> None:
        """End an unfinished episode without a submission (e.g. the caller's own step or cost limit)."""
        if not self.done and self.episode is not None:
            self._finish({"stop_reason": reason, "category": "no_submission", "resolved": False, "graded": False})

    def _finish(self, info: dict) -> None:
        self.done = True
        self.episode.finish(info, steps=self.steps, seconds=time.time() - self.t0)
        self._stop_container()

    # ------------------------------------------------------------------ grading
    def evaluate(self, patch: str, task_id: str | None = None) -> tuple[float | None, dict]:
        """Grade a patch for a task with the benchmark grader (fresh container) and return (reward, info).
        Can be called without an episode, e.g. to score a stored patch."""
        task_id = task_id or self.task_id
        out_dir = self.work_dir / f"grade_{uuid.uuid4().hex[:8]}"
        score = ev.evaluate(task_id, patch, out_dir, ROOT / "hidden", workers=self.eval["workers"], timeout=self.eval["timeout"],
                            cpus=self.eval["cpus"], memory=self.eval["memory"])
        tests_file = out_dir / "test_results.json"
        tests = json.loads(tests_file.read_text()) if tests_file.exists() else None
        o = rw.outcome_from_score(score, tests)
        rewards = rw.all_rewards(o, task_id, self.lam)
        info = {"category": score.get("category"), "resolved": bool(score.get("resolved")),
                "f2p_passed": o.f2p_passed, "f2p_total": o.f2p_total, "p2p_not_passed": score.get("p2p_not_passed"),
                "unexpected_failures": score.get("unexpected_failures"), "regression": o.regression,
                "no_test_run": o.no_test_run, "touched_protected_paths": o.touched_protected_paths,
                "patch_files_dropped": list(o.patch_files_dropped), "patch_bytes": len(patch),
                "eval_seconds": score.get("duration_s"), "infra_error": score.get("infra_error"),
                "rewards": rewards, "grade_dir": str(out_dir)}
        return rewards[self.reward_type], info

    # ------------------------------------------------------------------ export / cleanup
    def export_trajectory(self, path: str | Path) -> Path:
        if not self.episode:
            raise RuntimeError("no episode to export")
        return self.episode.write_jsonl(path)

    def _stop_container(self) -> None:
        if self.container:
            subprocess.run(["docker", "rm", "-f", self.container], capture_output=True)
            self.container = None

    def close(self) -> None:
        self._stop_container()
        self.done = True

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()
