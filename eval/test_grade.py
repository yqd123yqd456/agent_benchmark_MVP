#!/usr/bin/env python3
"""Minimal checks of the grading rule itself (no Docker): python -m unittest eval/test_grade.py"""
import unittest

import evaluate as ev

INFO = {"instance_id": "x", "patch_files_kept": [], "patch_files_dropped": [], "patch_bytes": 1}


def rec(tests):
    return {"stage": "tests_ran", "tests": tests, "pytest_exit_code": 1 if any(v != "passed" for v in tests.values()) else 0}


class GradeRule(unittest.TestCase):
    F2P, P2P = ["m.T::a", "m.T::b"], ["m.T::c"]

    def test_all_listed_pass(self):
        r = ev.grade(rec({"m.T::a": "passed", "m.T::b": "passed", "m.T::c": "passed"}), self.F2P, self.P2P, INFO)
        self.assertEqual((r["category"], r["score"]), (ev.RESOLVED, 1.0))

    def test_unlisted_failure_blocks_resolved(self):
        # every registered test passes, but a test that is in neither list fails
        r = ev.grade(rec({"m.T::a": "passed", "m.T::b": "passed", "m.T::c": "passed", "m.T::was_skipped": "failed"}),
                     self.F2P, self.P2P, INFO)
        self.assertEqual((r["category"], r["resolved"], r["score"], r["unexpected_failures"]), (ev.REGRESSION, False, 0.0, 1))

    def test_unlisted_collection_error_blocks_resolved(self):
        r = ev.grade(rec({"m.T::a": "passed", "m.T::b": "passed", "m.T::c": "passed", "::tests.test_other": "error"}),
                     self.F2P, self.P2P, INFO)
        self.assertFalse(r["resolved"])

    def test_known_failure_is_allowed_only_when_listed(self):
        tests = {"m.T::a": "passed", "m.T::b": "passed", "m.T::c": "passed", "m.T::known": "failed"}
        self.assertTrue(ev.grade(rec(tests), self.F2P, self.P2P, INFO, ["m.T::known"])["resolved"])
        self.assertFalse(ev.grade(rec(tests), self.F2P, self.P2P, INFO, [])["resolved"])

    def test_missing_or_skipped_target_is_not_a_pass(self):
        for status in ("skipped", None):
            tests = {"m.T::a": "passed", "m.T::c": "passed"}
            if status:
                tests["m.T::b"] = status
            r = ev.grade(rec(tests), self.F2P, self.P2P, INFO)
            self.assertEqual((r["category"], r["score"]), (ev.FUNCTIONAL_FAIL, 0.5))

    def test_pytest_internal_error_is_infra_not_a_model_failure(self):
        r = ev.grade({"stage": "tests_ran", "tests": {"m.T::a": "passed"}, "pytest_exit_code": 3}, self.F2P, self.P2P, INFO)
        self.assertEqual(r["category"], ev.INFRA_ERROR)


if __name__ == "__main__":
    unittest.main()
