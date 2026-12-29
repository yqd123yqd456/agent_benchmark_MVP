"""Tests of the environment helpers and the trajectory format that need neither Docker nor an API."""
import base64
import csv
import json
import shlex
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from rlenv import env as E  # noqa: E402
from rlenv import trajectory as tj  # noqa: E402


class Helpers(unittest.TestCase):
    def test_submission_rule(self):
        self.assertEqual(E.submission_of(f"{E.SUBMIT_MARKER}\ndiff --git a/x b/x\n", 0), "diff --git a/x b/x\n")
        self.assertEqual(E.submission_of(f"\n  {E.SUBMIT_MARKER}\n", 0), "")              # empty submission
        self.assertIsNone(E.submission_of(f"{E.SUBMIT_MARKER}\npatch", 1))                  # failed command cannot submit
        self.assertIsNone(E.submission_of(f"noise\n{E.SUBMIT_MARKER}\npatch", 0))           # marker must be the first line
        self.assertIsNone(E.submission_of("", 0))

    def test_observation_format(self):
        self.assertEqual(E.render_observation("hi\n", 0), "<returncode>0</returncode>\n<output>\nhi\n</output>")
        long = E.render_observation("x" * 12000, 1)
        self.assertIn("<returncode>1</returncode>", long)
        self.assertIn("2000 characters elided", long)
        self.assertLess(len(long), 11000)

    def test_supervised_command_carries_the_supervisor_and_payload(self):
        argv = shlex.split(E.supervised_command("echo 'a b' && false", 180))
        self.assertEqual(argv[:2], ["python", "-c"])
        self.assertEqual(json.loads(argv[3]), {"command": "echo 'a b' && false", "timeout": 180})
        blob = argv[2].split("b64decode(")[1].split(")")[0].strip("'\"")
        self.assertEqual(base64.b64decode(blob), (ROOT / "bench" / "command_supervisor.py").read_bytes().replace(b"\r\n", b"\n"))

    def test_tasks_and_sampling(self):
        tasks = E.load_tasks()
        self.assertEqual(len(tasks), 100)
        self.assertEqual(Counter(t["tier"] for t in tasks.values()), {"normal": 43, "hard": 43, "composite": 14})
        a, b = E.SQLGlotEnv(seed=7), E.SQLGlotEnv(seed=7)
        self.assertEqual([a.sample_task("hard") for _ in range(5)], [b.sample_task("hard") for _ in range(5)])
        self.assertTrue(all(tasks[a.sample_task("composite")]["kind"] == "composite" for _ in range(10)))
        with self.assertRaises(ValueError):
            a.sample_task("nope")
        with self.assertRaises(ValueError):
            E.SQLGlotEnv(reward_type="nope")

    def test_step_needs_reset(self):
        with self.assertRaises(RuntimeError):
            E.SQLGlotEnv().step("ls")


class TrajectoryFormat(unittest.TestCase):
    def test_episode_roundtrip_and_validation(self):
        ep = tj.Episode("sqlglot__pr9088", "binary", {"k": 1}, "task text")
        ep.add_step("ls", "<returncode>0</returncode>\n<output>\n</output>", 0, 0.0, False, False, 0.1)
        ep.add_step(E.SUBMIT_COMMAND, "…", 0, 1.0, True, False, 0.2)
        ep.finish({"stop_reason": "submitted", "category": "resolved", "resolved": True, "rewards": {"binary": 1.0}}, 2, 1.0)
        with tempfile.TemporaryDirectory() as d:
            lines = tj.read_jsonl(ep.write_jsonl(Path(d) / "e.jsonl"))
        self.assertEqual([l["type"] for l in lines], ["reset", "step", "step", "outcome"])
        self.assertEqual(tj.validate(lines), [])
        lines[1]["reward"] = 0.5
        self.assertTrue(tj.validate(lines))
        self.assertTrue(tj.validate(lines[1:]))

    def test_stored_runs_convert(self):
        with open(ROOT / "submission" / "results" / "per_task.csv", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        picks = [next(r for r in rows if r["category"] == c) for c in ("resolved", "functional_fail", "regression", "empty_patch")]
        picks.append(next(r for r in rows if r["stop_reason"] == "step_limit"))
        for row in picks:
            traj = json.loads((ROOT / row["trajectory_file"]).read_text(encoding="utf-8"))
            score = json.loads((ROOT / row["score_file"]).read_text(encoding="utf-8"))
            ep = tj.from_harness(traj, score, None, row, "graded_score")
            self.assertEqual(tj.validate(ep.lines), [], row["task_id"])
            steps = [l for l in ep.lines if l["type"] == "step"]
            n_actions = sum(len((m.get("extra") or {}).get("actions") or []) for m in traj["messages"] if m["role"] == "assistant")
            self.assertEqual(len(steps), n_actions)
            out = ep.lines[-1]
            self.assertEqual(out["rewards"]["binary"], 1.0 if row["resolved"] == "True" else 0.0)
            self.assertAlmostEqual(out["rewards"]["graded_score"], float(row["score"]), places=4)
            if row["stop_reason"] == "submitted":
                self.assertTrue(steps[-1]["terminated"])
                self.assertAlmostEqual(steps[-1]["reward"], float(row["score"]), places=4)
                self.assertIn(E.SUBMIT_MARKER, steps[-1]["action"])
            else:
                self.assertTrue(steps[-1]["truncated"])
                self.assertEqual(steps[-1]["reward"], 0.0)


if __name__ == "__main__":
    unittest.main()


class SplitAndSampling(unittest.TestCase):
    def test_split_is_frozen_complete_and_keeps_shared_prs_together(self):
        from rlenv import split as S
        sp = S.load_split()
        self.assertEqual(sp, S.build(), "the committed split is not what the rule produces")
        train, held = set(sp["train"]), set(sp["held_out"])
        self.assertEqual(len(train) + len(held), 100)
        self.assertFalse(train & held)
        self.assertEqual(train | held, set(E.load_tasks()))
        manifest = json.loads((ROOT / "submission" / "tasks" / "manifest.json").read_text(encoding="utf-8"))
        side = {t: ("train" if t in train else "held_out") for t in train | held}
        by_pr = {}
        for t in manifest["tasks"]:
            for pr in t["source_prs"]:
                self.assertEqual(by_pr.setdefault(pr, side[t["task_id"]]), side[t["task_id"]], f"PR {pr} is on both sides")
        for tier in ("normal", "hard", "composite"):
            self.assertGreater(sp["counts"]["held_out"][tier], 0)
            self.assertGreater(sp["counts"]["train"][tier], sp["counts"]["held_out"][tier])

    def test_sampling_modes(self):
        from rlenv import split as S
        from rlenv.sampling import difficulty_weights, solve_rates
        sp, tasks = S.load_split(), E.load_tasks()
        env = E.SQLGlotEnv(seed=3)
        self.assertTrue(all(env.sample_task(split="held_out") in sp["held_out"] for _ in range(50)))
        self.assertTrue(all(env.sample_task(split="train", tier="composite") in sp["train"] for _ in range(20)))
        tiers = Counter(tasks[env.sample_task(mode="stratified")]["tier"] for _ in range(600))
        self.assertTrue(all(150 < tiers[t] < 250 for t in ("normal", "hard", "composite")), tiers)   # 14 composites still get ~1/3
        uni = Counter(tasks[env.sample_task()]["tier"] for _ in range(600))
        self.assertLess(uni["composite"], 130)
        rates = solve_rates(sp["train"])
        self.assertTrue(all(v["runs"] >= 3 and 0 < v["rate"] < 1 for v in rates.values()))
        w = difficulty_weights(sp["train"])
        always = [t for t, v in rates.items() if v["resolved"] == v["runs"]]
        mixed = [t for t, v in rates.items() if 0 < v["resolved"] < v["runs"]]
        self.assertTrue(always and mixed)
        self.assertGreater(min(w[t] for t in mixed), max(w[t] for t in always) - 1e-9)
        drawn = Counter(env.sample_task(split="train", mode="difficulty") for _ in range(3000))
        self.assertGreater(sum(drawn[t] for t in mixed) / len(mixed), sum(drawn[t] for t in always) / len(always))
        for bad in ({"mode": "difficulty"}, {"mode": "difficulty", "split": "held_out"}, {"mode": "x"}, {"split": "x"}):
            with self.assertRaises(ValueError):
                env.sample_task(**bad)
