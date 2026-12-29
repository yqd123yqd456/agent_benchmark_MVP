"""One JSONL format for episodes, whether they come from `SQLGlotEnv` or from a stored harness run.

Lines of one episode file, in order:
  {"type": "reset",   "episode_id", "task_id", "reward_type", "observation", "info", "source"}
  {"type": "step",    "episode_id", "t", "action", "observation", "returncode", "reward",
                      "terminated", "truncated", "seconds", ["thought"]}          (one per shell command)
  {"type": "outcome", "episode_id", "task_id", "stop_reason", "category", "resolved", "rewards": {...},
                      "steps", "seconds", ...}

`reward` on a step is the reward of the episode's configured reward type: 0 on every step but the
last. The outcome line carries every reward type, so a consumer can relabel the episode without
re-grading. Thoughts (the model's text before a command) exist only for converted harness runs.

Convert stored benchmark runs:
  python -m rlenv.trajectory --out analysis/trajectories            # the 300 final records
  python -m rlenv.trajectory --out DIR --all                        # every stored record
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
import time
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_VERSION = 1
STEP_KEYS = ("type", "episode_id", "t", "action", "observation", "returncode", "reward", "terminated", "truncated", "seconds")


class Episode:
    def __init__(self, task_id: str, reward_type: str, info: dict, observation: str, source: dict | None = None,
                 episode_id: str | None = None):
        self.episode_id = episode_id or uuid.uuid4().hex[:12]
        self.task_id, self.reward_type = task_id, reward_type
        self.lines: list[dict] = [{"type": "reset", "schema_version": SCHEMA_VERSION, "episode_id": self.episode_id,
                                   "task_id": task_id, "reward_type": reward_type, "observation": observation, "info": info,
                                   "source": source or {"kind": "rlenv", "started_at": time.time()}}]
        self.t = 0
        self.outcome: dict | None = None

    def add_step(self, action: str, observation: str | None, returncode, reward, terminated: bool, truncated: bool,
                 seconds: float | None, thought: str | None = None) -> None:
        line = {"type": "step", "episode_id": self.episode_id, "t": self.t, "action": action, "observation": observation,
                "returncode": returncode, "reward": reward, "terminated": terminated, "truncated": truncated,
                "seconds": None if seconds is None else round(seconds, 3)}
        if thought:
            line["thought"] = thought
        self.lines.append(line)
        self.t += 1

    def finish(self, info: dict, steps: int, seconds: float | None) -> None:
        self.outcome = {"type": "outcome", "episode_id": self.episode_id, "task_id": self.task_id, "steps": steps,
                        "seconds": None if seconds is None else round(seconds, 1),
                        **{k: v for k, v in info.items() if k != "grade_dir"}}
        self.lines.append(self.outcome)

    def write_jsonl(self, path: str | Path) -> Path:
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            for line in self.lines:
                f.write(json.dumps(line, ensure_ascii=False) + "\n")
        return path


def read_jsonl(path: str | Path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def validate(lines: list[dict]) -> list[str]:
    """Structural problems of one episode (empty list = valid)."""
    problems = []
    if not lines or lines[0].get("type") != "reset":
        return ["first line is not a reset line"]
    steps = [l for l in lines if l.get("type") == "step"]
    outcomes = [l for l in lines if l.get("type") == "outcome"]
    if len(outcomes) != 1 or lines[-1].get("type") != "outcome":
        problems.append("there must be exactly one outcome line and it must be last")
    if [s.get("t") for s in steps] != list(range(len(steps))):
        problems.append("step indices are not 0..n-1")
    for s in steps:
        missing = [k for k in STEP_KEYS if k not in s]
        if missing:
            problems.append(f"step {s.get('t')} lacks {missing}")
    if any(s["terminated"] or s["truncated"] for s in steps[:-1]):
        problems.append("a step before the last one is marked terminated/truncated")
    if any(s["reward"] not in (0, 0.0) for s in steps[:-1]):
        problems.append("a non-final step has a non-zero reward")
    if len({l.get("episode_id") for l in lines}) != 1:
        problems.append("lines of several episodes in one file")
    return problems


# ---------------------------------------------------------------- stored harness runs -> episodes
def from_harness(traj: dict, score: dict, tests: dict | None, row: dict, reward_type: str = "graded_score") -> Episode:
    """Convert one stored mini-swe-agent trajectory (+ its grader output) into an Episode.

    `row` is the record's row in per_task.csv / all_records.csv; its counts are used for the rewards
    because they are already re-graded with the final grader.
    """
    from . import rewards as rw
    task_id = row.get("task_id") or row.get("instance_id")
    o = rw.outcome_from_record(row, tests)
    o = rw.Outcome(o.category, o.resolved, o.f2p_passed, o.f2p_total, o.p2p_not_passed, o.unexpected_failures, tests,
                   tuple(score.get("patch_files_dropped") or ()), tuple(score.get("patch_files_reverted") or ()))
    rewards = rw.all_rewards(o, task_id)
    msgs = traj.get("messages", [])
    info_t = traj.get("info", {})
    first_user = next((m.get("content") or "" for m in msgs if m.get("role") == "user"), "")
    ep = Episode(task_id=task_id, reward_type=reward_type, observation=first_user,
                 info={"task_id": task_id, "reward_type": reward_type, "note": "observation is the harness's full first user message"},
                 source={"kind": "harness_run", "run_id": row.get("run_id"), "condition": row.get("condition"),
                         "model": row.get("model"), "runtime_protocol": info_t.get("runtime_protocol"),
                         "mini_swe_agent": info_t.get("mini_version"), "api_calls": (info_t.get("model_stats") or {}).get("api_calls"),
                         "cost_usd": (info_t.get("model_stats") or {}).get("instance_cost"),
                         "trajectory_file": row.get("trajectory_file"), "score_file": row.get("score_file")},
                 episode_id=f"{task_id}__{row.get('condition')}__{str(row.get('run_id')).replace('/', '_')}"[:120])
    i = 0
    while i < len(msgs):
        m = msgs[i]
        if m.get("role") != "assistant":
            i += 1
            continue
        actions = [a.get("command", "") for a in ((m.get("extra") or {}).get("actions") or [])]
        tools = []
        j = i + 1
        while j < len(msgs) and msgs[j].get("role") == "tool":
            tools.append(msgs[j])
            j += 1
        thought = m.get("content") if isinstance(m.get("content"), str) else None
        for k, cmd in enumerate(actions):
            t = tools[k] if k < len(tools) else None
            code = (t.get("extra") or {}).get("returncode") if t else None
            try:
                code = int(code) if code not in (None, "") else None
            except (TypeError, ValueError):
                code = None
            ep.add_step(cmd, t.get("content") if t else None, code, 0.0, False, False, None, thought if k == 0 else None)
        i = j
    steps = [l for l in ep.lines if l["type"] == "step"]
    submitted = info_t.get("exit_status") == "Submitted"
    if steps:
        steps[-1]["terminated"], steps[-1]["truncated"] = submitted, not submitted
        steps[-1]["reward"] = rewards[reward_type] if submitted else 0.0
    ep.finish({"stop_reason": row.get("stop_reason") or info_t.get("exit_status"), "exit_status": info_t.get("exit_status"),
               "category": row.get("category"), "resolved": o.resolved, "f2p_passed": o.f2p_passed, "f2p_total": o.f2p_total,
               "p2p_not_passed": o.p2p_not_passed, "unexpected_failures": o.unexpected_failures, "regression": o.regression,
               "no_test_run": o.no_test_run, "touched_protected_paths": o.touched_protected_paths,
               "patch_bytes": len(info_t.get("submission") or ""), "rewards": rewards}, steps=len(steps), seconds=None)
    return ep


def convert_stored(out_dir: Path, all_records: bool = False, reward_type: str = "graded_score") -> dict:
    table = ROOT / "submission" / "results" / ("all_records.csv" if all_records else "per_task.csv")
    with open(table, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    n = steps = 0
    problems = []
    index = []
    for row in rows:
        if not row.get("trajectory_file"):
            continue
        traj = json.loads((ROOT / row["trajectory_file"]).read_text(encoding="utf-8"))
        score_path = ROOT / row["score_file"]
        score = json.loads(score_path.read_text(encoding="utf-8")) if score_path.exists() else {}
        tests_path = score_path.parent / "test_results.json"
        tests = json.loads(tests_path.read_text(encoding="utf-8")) if tests_path.exists() else None
        ep = from_harness(traj, score, tests, row, reward_type)
        bad = validate(ep.lines)
        if bad:
            problems.append({"episode": ep.episode_id, "problems": bad})
        ep.write_jsonl(out_dir / f"{ep.episode_id}.jsonl")
        n += 1
        steps += ep.t
        index.append({"episode_id": ep.episode_id, "task_id": ep.task_id, "condition": row.get("condition"),
                      "steps": ep.t, "category": row.get("category"), **{f"reward_{k}": v for k, v in ep.outcome["rewards"].items()}})
    with open(out_dir / "index.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(index[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(index)
    return {"episodes": n, "steps": steps, "invalid": problems, "table": table.relative_to(ROOT).as_posix(), "out_dir": str(out_dir)}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--all", action="store_true", help="every stored record instead of the 300 final ones")
    ap.add_argument("--reward-type", default="graded_score")
    a = ap.parse_args()
    res = convert_stored(a.out, a.all, a.reward_type)
    print(json.dumps(res, indent=1))
    sys.exit(1 if res["invalid"] else 0)


if __name__ == "__main__":
    main()
