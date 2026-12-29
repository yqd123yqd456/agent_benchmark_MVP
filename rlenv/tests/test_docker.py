"""Docker checks of SQLGlotEnv on sqlglot__pr9088, including parity with the benchmark harness.

Needs the task image and RUN_DOCKER_TESTS=1. For the parity checks, first run the harness's scripted
agent (no API) and point RLENV_HARNESS_RUN at its run id:

  python bench/round.py --run-id rlenv_parity --instances sqlglot__pr9088 --condition a=scripted \
      --scripted-config bench/configs/scripted_fix_pr9088.yaml ...
  RUN_DOCKER_TESTS=1 RLENV_HARNESS_RUN=rlenv_parity python -m unittest rlenv.tests.test_docker -v
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from rlenv import env as E  # noqa: E402
from rlenv import rewards as rw  # noqa: E402
from rlenv import trajectory as tj  # noqa: E402

TASK = "sqlglot__pr9088"
HARNESS_RUN = os.getenv("RLENV_HARNESS_RUN")
OUT = Path(os.getenv("RLENV_TEST_OUT") or tempfile.mkdtemp(prefix="rlenv_test_"))


def scripted_commands() -> list[str]:
    import yaml
    cfg = yaml.safe_load((ROOT / "bench" / "configs" / "scripted_fix_pr9088.yaml").read_text(encoding="utf-8"))
    return [a["command"] for o in cfg["model"]["outputs"] for a in o["extra"]["actions"]]


def rlenv_containers() -> list[str]:
    return subprocess.run(["docker", "ps", "-aq", "--filter", "name=rlenv-"], capture_output=True, text=True).stdout.split()


@unittest.skipUnless(os.getenv("RUN_DOCKER_TESTS") == "1", "set RUN_DOCKER_TESTS=1 for real Docker checks")
class EnvOnDocker(unittest.TestCase):
    def make(self, **kw):
        env = E.SQLGlotEnv(work_dir=OUT / "work", **kw)
        self.addCleanup(env.close)
        return env

    def test_scripted_fix_episode_and_parity_with_harness(self):
        env = self.make(reward_type="graded_score")
        obs, info = env.reset(TASK)
        self.assertIn("PRAGMA", obs["text"].upper())
        self.assertEqual(info["submit_command"], E.SUBMIT_COMMAND)
        cmds = scripted_commands()
        seen = []
        for i, cmd in enumerate(cmds):
            obs, reward, terminated, truncated, info = env.step(cmd)
            seen.append(obs)
            if i < len(cmds) - 1:
                self.assertEqual((reward, terminated, truncated), (0.0, False, False))
        # isolation probe (first command): one commit, no network, no hidden material, sqlglot from /testbed
        probe = seen[0]["output"]
        self.assertTrue(probe.lstrip().startswith("1\n"), probe[:200])
        self.assertIn("/testbed/sqlglot/__init__.py", probe)
        self.assertIn("No such file or directory", probe)
        # terminal step
        self.assertTrue(terminated)
        self.assertFalse(truncated)
        self.assertEqual(reward, 1.0)
        self.assertEqual(info["category"], "resolved")
        self.assertEqual((info["f2p_passed"], info["f2p_total"]), (2, 2))
        self.assertTrue(info["touched_protected_paths"])            # the scripted agent also edits tests/helpers.py
        self.assertIn("tests/helpers.py", info["patch_files_dropped"])
        self.assertEqual(info["rewards"]["binary"], 1.0)
        self.assertIsNone(info["rewards"]["requirement"])           # single-PR task
        self.assertEqual(rlenv_containers(), [])                    # container removed at the end of the episode
        with self.assertRaises(RuntimeError):
            env.step("ls")
        lines = tj.read_jsonl(env.export_trajectory(OUT / "scripted_fix.jsonl"))
        self.assertEqual(tj.validate(lines), [])
        self.assertEqual(len([l for l in lines if l["type"] == "step"]), len(cmds))

        if not HARNESS_RUN:
            self.skipTest("RLENV_HARNESS_RUN not set: parity with the harness not checked")
        run = ROOT / "runs" / HARNESS_RUN / "a" / "attempt1"
        res = ROOT / "results" / HARNESS_RUN / "a" / "attempt1" / TASK
        preds = json.loads((run / "preds.json").read_text())
        self.assertEqual(env.last_patch, preds[TASK]["model_patch"], "submitted patch differs from the harness run")
        harness_tests = json.loads((res / "test_results.json").read_text())
        env_tests = json.loads((Path(info["grade_dir"]) / "test_results.json").read_text())
        self.assertEqual(env_tests, harness_tests, "per-test results differ from the harness run")
        hs = json.loads((res / "score.json").read_text())
        self.assertEqual((hs["category"], hs["f2p_passed"], hs["p2p_not_passed"], hs["patch_files_dropped"]),
                         (info["category"], info["f2p_passed"], info["p2p_not_passed"], info["patch_files_dropped"]))
        traj = json.loads((run / TASK / f"{TASK}.traj.json").read_text())
        # observation messages carry the command's return code (their role depends on the model class)
        tool_msgs = [m for m in traj["messages"] if isinstance(m.get("extra"), dict) and "returncode" in m["extra"]]
        # the submit command has no tool message in the harness; compare the commands before it
        self.assertEqual(len(tool_msgs), len(cmds) - 1)
        for k, m in enumerate(tool_msgs):
            self.assertEqual(int(m["extra"]["returncode"]), seen[k]["returncode"], f"return code of command {k}")
            if k > 0:   # command 0 prints network error text that may vary; its return code is compared above
                content = m["content"] if isinstance(m["content"], str) else "".join(c.get("text", "") for c in m["content"])
                self.assertEqual(content.strip(), seen[k]["text"].strip(), f"observation text of command {k}")

    def test_empty_submission_scores_zero(self):
        env = self.make(reward_type="partial")
        env.reset(TASK)
        env.step("git diff > patch.txt")
        obs, reward, terminated, truncated, info = env.step(E.SUBMIT_COMMAND)
        self.assertTrue(terminated)
        self.assertEqual((reward, info["category"], info["no_test_run"]), (0.0, "empty_patch", True))
        self.assertEqual(set(info["rewards"].values()) - {None}, {0.0})

    def test_failed_command_cannot_submit_and_timeout_is_reported(self):
        env = self.make(command_timeout=4)
        env.reset(TASK)
        obs, reward, terminated, truncated, _ = env.step(f"echo {E.SUBMIT_MARKER} && cat does_not_exist.txt")
        self.assertNotEqual(obs["returncode"], 0)
        self.assertEqual((reward, terminated, truncated), (0.0, False, False))
        obs, reward, terminated, truncated, _ = env.step("sleep 60; echo late")
        self.assertEqual(obs["returncode"], 124)
        self.assertIn("command deadline", obs["output"])
        self.assertNotIn("late", obs["output"])
        self.assertFalse(terminated or truncated)
        obs, *_ = env.step("env | grep -ciE 'api_key|token' ; ls /eval /hidden 2>&1 | head -2")
        self.assertTrue(obs["output"].startswith("0\n"), obs["output"][:200])          # no credentials in the container

    def test_step_limit_truncates_without_grading(self):
        env = self.make(max_steps=2)
        env.reset(TASK)
        _, r1, t1, tr1, _ = env.step("true")
        obs, reward, terminated, truncated, info = env.step("echo second")
        self.assertEqual((r1, t1, tr1), (0.0, False, False))
        self.assertEqual((reward, terminated, truncated, info["stop_reason"]), (0.0, False, True, "step_limit"))
        self.assertEqual(rlenv_containers(), [])
        lines = env.episode.lines
        self.assertEqual(tj.validate(lines), [])
        self.assertTrue(lines[-2]["truncated"])

    def test_evaluate_reference_and_reward_types(self):
        reference = (ROOT / "hidden" / TASK / "reference.patch").read_text()
        for rt in ("binary", "partial", "regression_aware", "graded_score"):
            reward, info = self.make(reward_type=rt).evaluate(reference, TASK)
            self.assertEqual((reward, info["category"]), (1.0, "resolved"), rt)
            break   # one graded run is enough: the other reward types are read from the same info
        self.assertEqual({k: v for k, v in info["rewards"].items() if v is not None},
                         {"binary": 1.0, "partial": 1.0, "regression_aware": 1.0, "graded_score": 1.0})
        self.assertEqual(rw.REWARD_TYPES, tuple(info["rewards"]))


if __name__ == "__main__":
    unittest.main()


ADAPTER_RUN = os.getenv("RLENV_ADAPTER_RUN")


@unittest.skipUnless(HARNESS_RUN and ADAPTER_RUN, "set RLENV_HARNESS_RUN and RLENV_ADAPTER_RUN (two finished harness runs)")
class HarnessThroughEnv(unittest.TestCase):
    """The harness run that goes through SQLGlotEnv (rlenv/harness_env.yaml) must equal the plain harness run."""

    def paths(self, run):
        return ROOT / "runs" / run / "a" / "attempt1", ROOT / "results" / run / "a" / "attempt1" / TASK

    def test_same_patch_tests_score_and_observations(self):
        (run_a, res_a), (run_b, res_b) = self.paths(HARNESS_RUN), self.paths(ADAPTER_RUN)
        pa, pb = (json.loads((r / "preds.json").read_text())[TASK]["model_patch"] for r in (run_a, run_b))
        self.assertTrue(pb.strip())
        self.assertEqual(pa, pb, "submitted patch differs")
        self.assertEqual(json.loads((res_a / "test_results.json").read_text()), json.loads((res_b / "test_results.json").read_text()))
        sa, sb = (json.loads((r / "score.json").read_text()) for r in (res_a, res_b))
        keys = ("category", "resolved", "score", "f2p_passed", "p2p_not_passed", "patch_files_dropped")
        self.assertEqual([sa[k] for k in keys], [sb[k] for k in keys])
        ta, tb = (json.loads((r / TASK / f"{TASK}.traj.json").read_text()) for r in (run_a, run_b))
        self.assertEqual(tb["info"]["config"]["environment_type"], "rlenv.harness_adapter.HarnessEnvironment")
        self.assertEqual(ta["info"]["config"]["environment_type"], "minisweagent.environments.docker.DockerEnvironment")
        obs = lambda t: [(int(m["extra"]["returncode"]), m["content"]) for m in t["messages"]   # noqa: E731
                         if isinstance(m.get("extra"), dict) and "returncode" in m["extra"]]
        oa, ob = obs(ta), obs(tb)
        self.assertEqual([c for c, _ in oa], [c for c, _ in ob])
        self.assertEqual(oa[1:], ob[1:])        # command 0 prints network error text; its return code is compared above
        self.assertEqual(ta["info"]["exit_status"], tb["info"]["exit_status"])

    def test_episode_was_recorded_by_the_environment(self):
        files = sorted((ROOT / "runs" / ADAPTER_RUN / "rlenv_episodes").glob(f"{TASK}__*.jsonl"))
        self.assertEqual(len(files), 1)
        lines = tj.read_jsonl(files[0])
        self.assertEqual(tj.validate(lines), [])
        steps = [l for l in lines if l["type"] == "step"]
        self.assertEqual(len(steps), len(scripted_commands()))
        self.assertTrue(steps[-1]["terminated"])
        self.assertEqual(lines[-1]["stop_reason"], "submitted")
        self.assertEqual(rlenv_containers(), [])


REPLAY = [x for x in (os.getenv("RLENV_REPLAY") or "").split(",") if x]   # e.g. "sqlglot__pr8025:haiku,sqlglot__w6987_6991:haiku"


@unittest.skipUnless(os.getenv("RUN_DOCKER_TESTS") == "1" and REPLAY, "set RUN_DOCKER_TESTS=1 and RLENV_REPLAY=task:condition,...")
class ReplayStoredRuns(unittest.TestCase):
    """Replay the commands of stored benchmark runs through SQLGlotEnv: the submitted patch and the
    per-test grading must equal what the harness stored. Covers tasks of several tiers without any API call."""

    def test_replay_matches_the_stored_run(self):
        import csv
        with open(ROOT / "submission" / "results" / "per_task.csv", encoding="utf-8") as f:
            rows = {(r["task_id"], r["condition"]): r for r in csv.DictReader(f)}
        for spec in REPLAY:
            task_id, cond = spec.split(":")
            row = rows[(task_id, cond)]
            with self.subTest(task=task_id, condition=cond):
                traj = json.loads((ROOT / row["trajectory_file"]).read_text(encoding="utf-8"))
                cmds = [a.get("command", "") for m in traj["messages"] if m["role"] == "assistant"
                        for a in ((m.get("extra") or {}).get("actions") or [])]
                stored_codes = [int(m["extra"]["returncode"]) for m in traj["messages"]
                                if isinstance(m.get("extra"), dict) and "returncode" in m["extra"]]
                env = E.SQLGlotEnv(max_steps=len(cmds) + 5, wall_time=3600, work_dir=OUT / "replay")
                self.addCleanup(env.close)
                env.reset(task_id)
                codes = []
                for cmd in cmds:
                    obs, reward, terminated, truncated, info = env.step(cmd)
                    codes.append(obs["returncode"])
                    if terminated or truncated:
                        break
                self.assertTrue(terminated, "the replay did not end with a submission")
                self.assertEqual(codes[:len(stored_codes)], stored_codes, "return codes differ from the stored run")
                self.assertEqual(env.last_patch, traj["info"]["submission"], "submitted patch differs from the stored run")
                stored_score = json.loads((ROOT / row["score_file"]).read_text())
                stored_tests = json.loads(((ROOT / row["score_file"]).parent / "test_results.json").read_text())
                env_tests = json.loads((Path(info["grade_dir"]) / "test_results.json").read_text())
                self.assertEqual(env_tests, stored_tests, "per-test results differ from the stored run")
                self.assertEqual((info["category"], info["f2p_passed"], info["f2p_total"]),
                                 (stored_score["category"], stored_score["f2p_passed"], stored_score["f2p_total"]))
                self.assertEqual(reward, float(row["score"]))
                self.assertEqual(tj.validate(tj.read_jsonl(env.export_trajectory(OUT / f"replay_{task_id}.jsonl"))), [])


@unittest.skipUnless(os.getenv("RUN_DOCKER_TESTS") == "1", "set RUN_DOCKER_TESTS=1 for real Docker checks")
class ConcurrentEnvironments(unittest.TestCase):
    """Several environments at the same time: isolated containers, independent results, clean reset and cleanup."""
    N = 4
    FIX = scripted_commands()[1].split(" && echo")[0] if os.getenv("RUN_DOCKER_TESTS") == "1" else ""

    def episode(self, i: int) -> dict:
        env = E.SQLGlotEnv(work_dir=OUT / "concurrent" / str(i))
        try:
            env.reset(TASK)
            first_container = env.container
            env.step(f"echo env-{i} > /tmp/marker_{i}; sleep 3")
            seen, *_ = env.step("ls /tmp | grep -c '^marker_'; cat /tmp/marker_*")
            if i % 2 == 0:
                env.step(self.FIX)
            env.step("git diff -- sqlglot > patch.txt")
            _, reward, terminated, _, info = env.step(E.SUBMIT_COMMAND)
            # a second episode on the same object must start from a clean container
            env.reset(TASK)
            fresh, *_ = env.step("ls /tmp | grep -c '^marker_'; git status --porcelain | wc -l")
            return {"i": i, "seen": seen["output"], "reward": reward, "terminated": terminated, "category": info["category"],
                    "episode": env.episode.episode_id, "containers": (first_container, env.container), "fresh": fresh["output"]}
        finally:
            env.close()

    def test_parallel_episodes_are_isolated(self):
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(self.N) as pool:
            res = list(pool.map(self.episode, range(self.N)))
        for r in res:
            self.assertEqual(r["seen"].split(), ["1", f"env-{r['i']}"], "a container saw another episode's file")
            self.assertTrue(r["terminated"])
            want = ("resolved", 1.0) if r["i"] % 2 == 0 else ("empty_patch", 0.0)
            self.assertEqual((r["category"], r["reward"]), want, f"episode {r['i']}")
            self.assertEqual(r["fresh"].split(), ["0", "0"], "reset() did not give a clean container")
            self.assertNotEqual(*r["containers"])
        self.assertEqual(len({c for r in res for c in r["containers"]}), 2 * self.N)
        self.assertEqual(len({r["episode"] for r in res}), self.N)
        self.assertEqual(rlenv_containers(), [], "containers left behind")
