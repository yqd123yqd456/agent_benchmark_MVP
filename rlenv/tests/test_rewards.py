"""Unit tests of rlenv.rewards (no Docker, no API). Run: python -m unittest discover -s rlenv/tests -v"""
import csv
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from rlenv import rewards as rw  # noqa: E402


def o(category="functional_fail", resolved=False, fp=0, ft=4, p2p=0, unx=0, tests=None):
    return rw.Outcome(category, resolved, fp, ft, p2p, unx, tests)


class RewardDefinitions(unittest.TestCase):
    def test_resolved(self):
        x = o("resolved", True, 4, 4)
        self.assertEqual((rw.binary(x), rw.partial(x), rw.regression_aware(x), rw.graded_score(x)), (1.0, 1.0, 1.0, 1.0))

    def test_partial_without_regression(self):
        x = o(fp=1, ft=4)
        self.assertEqual((rw.binary(x), rw.partial(x), rw.regression_aware(x), rw.graded_score(x)), (0.0, 0.25, 0.25, 0.25))

    def test_all_targets_pass_but_regression(self):
        x = o("regression", fp=4, ft=4, p2p=1)
        self.assertEqual(rw.binary(x), 0.0)
        self.assertEqual(rw.partial(x), 1.0)            # partial ignores the regression
        self.assertEqual(rw.regression_aware(x), 0.0)   # 1 - 1
        self.assertEqual(rw.regression_aware(x, lam=0.5), 0.5)
        self.assertEqual(rw.graded_score(x), 0.0)

    def test_partial_with_regression_can_be_negative(self):
        x = o("fail_and_regression", fp=1, ft=4, unx=2)
        self.assertEqual(rw.regression_aware(x), -0.75)
        self.assertEqual(rw.graded_score(x), 0.0)

    def test_no_test_run_is_zero_and_flagged(self):
        for cat in ("empty_patch", "invalid_patch", "eval_timeout"):
            x = o(cat, fp=0, ft=4)
            self.assertTrue(x.no_test_run)
            self.assertEqual([rw.compute(t, x) for t in ("binary", "partial", "regression_aware", "graded_score")], [0.0] * 4)

    def test_infrastructure_error_has_no_reward(self):
        x = o("infra_error")
        self.assertEqual([rw.compute(t, x) for t in ("binary", "partial", "regression_aware", "graded_score")], [None] * 4)

    def test_unknown_type(self):
        with self.assertRaises(ValueError):
            rw.compute("nope", o())


class RequirementReward(unittest.TestCase):
    TASK = "sqlglot__w8667_8674"

    def test_map_exists_for_every_composite(self):
        cov = json.loads(rw.COVERAGE_FILE.read_text(encoding="utf-8"))
        self.assertEqual(len(cov), 14)
        for tid in cov:
            self.assertGreaterEqual(len(rw.requirements_of(tid)), 2, tid)

    def test_equal_weight_per_requirement(self):
        reqs = rw.requirements_of(self.TASK)
        all_tests = {t for r in reqs for t in r["tests"]}
        ok = {t: "passed" for t in all_tests}
        self.assertEqual(rw.requirement(o("resolved", True, 12, 12, tests=ok), self.TASK), 1.0)
        # break exactly one requirement: it loses 1/K regardless of how many tests it has
        broken = dict(ok)
        only_first = [t for t in reqs[0]["tests"] if all(t not in r["tests"] for r in reqs[1:])]
        if only_first:
            broken[only_first[0]] = "failed"
            got = rw.requirement(o(fp=11, ft=12, tests=broken), self.TASK)
            self.assertAlmostEqual(got, (len(reqs) - 1) / len(reqs))

    def test_missing_test_counts_as_not_solved(self):
        self.assertEqual(rw.requirement(o(fp=0, ft=12, tests={}), self.TASK), 0.0)
        self.assertEqual(rw.requirement(o("empty_patch", ft=12), self.TASK), 0.0)

    def test_single_pr_task_has_no_requirement_reward(self):
        self.assertIsNone(rw.requirement(o("resolved", True, 1, 1, tests={}), "sqlglot__pr9088"))


class AgainstStoredResults(unittest.TestCase):
    """The offline rewards must agree with what the grader stored for the 300 final records."""

    def test_binary_and_graded_score_match_per_task_csv(self):
        with open(ROOT / "submission" / "results" / "per_task.csv", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 300)
        for r in rows:
            x = rw.outcome_from_record(r)
            self.assertEqual(rw.binary(x), 1.0 if r["resolved"] == "True" else 0.0, r["task_id"])
            self.assertAlmostEqual(rw.graded_score(x), float(r["score"]), places=4, msg=f"{r['task_id']} {r['condition']}")

    def test_outcome_from_score_file(self):
        with open(ROOT / "submission" / "results" / "per_task.csv", encoding="utf-8") as f:
            row = next(csv.DictReader(f))
        score = json.loads((ROOT / row["score_file"]).read_text())
        x = rw.outcome_from_score(score)
        self.assertEqual(x.resolved, row["resolved"] == "True")
        self.assertEqual(x.f2p_total, int(row["f2p_total"]))


if __name__ == "__main__":
    unittest.main()
