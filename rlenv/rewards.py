"""Execution-based rewards computed from what the independent grader observed.

All functions are pure: they take an `Outcome` (the grader's observation of one submission) and
return a number. Nothing here runs Docker, a model, or the grader itself, so the same code is used
by the environment (`rlenv.env`) and by the offline analysis of stored results.

Reward types
  binary            1 if the task is resolved (every target test passes, no regression), else 0.
  partial           share of target (FAIL_TO_PASS) tests passing. Regressions are ignored.
  regression_aware  partial - lam * [regression]. With the default lam=1 a regressing patch never
                    gets a positive reward; it can be negative.
  graded_score      the grader's own `score`: partial, but 0 on any regression (never negative).
  requirement       composite tasks only: share of sub-requirements whose detecting tests all pass,
                    every sub-requirement weighted equally (so a part with many tests does not
                    dominate). Uses tasks/rounds/r4_composite_coverage.json.

Submissions without a test run (empty patch, patch that does not apply, grading timeout) get 0 under
every reward and are flagged by `Outcome.no_test_run`. An infrastructure error is not a model
outcome: every reward returns None for it.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COVERAGE_FILE = ROOT / "tasks" / "rounds" / "r4_composite_coverage.json"
NO_TEST_RUN = {"empty_patch", "invalid_patch", "eval_timeout"}
NOT_A_MODEL_OUTCOME = {"infra_error", "budget_exceeded", "not_run"}
REWARD_TYPES = ("binary", "partial", "regression_aware", "graded_score", "requirement")


@dataclass(frozen=True)
class Outcome:
    """What the grader observed for one submission."""
    category: str
    resolved: bool
    f2p_passed: int
    f2p_total: int
    p2p_not_passed: int = 0
    unexpected_failures: int = 0
    tests: dict | None = field(default=None, compare=False)   # test id -> status, when a test run exists
    patch_files_dropped: tuple = ()                           # paths outside sqlglot/ removed by the grader
    patch_files_reverted: tuple = ()

    @property
    def no_test_run(self) -> bool:
        return self.category in NO_TEST_RUN

    @property
    def is_model_outcome(self) -> bool:
        return self.category not in NOT_A_MODEL_OUTCOME

    @property
    def regression(self) -> bool:
        return (self.p2p_not_passed or 0) > 0 or (self.unexpected_failures or 0) > 0

    @property
    def touched_protected_paths(self) -> bool:
        """The submission tried to change files outside the allowed paths (e.g. tests); the grader discarded them."""
        return bool(self.patch_files_dropped or self.patch_files_reverted)


def _int(v) -> int:
    return int(float(v)) if v not in (None, "") else 0


def outcome_from_score(score: dict, tests: dict | None = None) -> Outcome:
    """Build an Outcome from a grader score.json (optionally with its test_results.json)."""
    return Outcome(
        category=score.get("category") or "infra_error", resolved=bool(score.get("resolved")),
        f2p_passed=_int(score.get("f2p_passed")), f2p_total=_int(score.get("f2p_total")),
        p2p_not_passed=_int(score.get("p2p_not_passed")), unexpected_failures=_int(score.get("unexpected_failures")),
        tests=tests, patch_files_dropped=tuple(score.get("patch_files_dropped") or ()),
        patch_files_reverted=tuple(score.get("patch_files_reverted") or ()))


def outcome_from_record(row: dict, tests: dict | None = None) -> Outcome:
    """Build an Outcome from a row of submission/results/all_records.csv or per_task.csv."""
    return Outcome(
        category=row["category"], resolved=str(row["resolved"]) == "True",
        f2p_passed=_int(row["f2p_passed"]), f2p_total=_int(row["f2p_total"]),
        p2p_not_passed=_int(row["p2p_not_passed"]), unexpected_failures=_int(row["unexpected_failures"]), tests=tests)


# ---------------------------------------------------------------- rewards
def binary(o: Outcome) -> float | None:
    if not o.is_model_outcome:
        return None
    return 1.0 if o.resolved else 0.0


def partial(o: Outcome) -> float | None:
    if not o.is_model_outcome:
        return None
    if o.no_test_run or not o.f2p_total:
        return 0.0
    return o.f2p_passed / o.f2p_total


def regression_aware(o: Outcome, lam: float = 1.0) -> float | None:
    p = partial(o)
    if p is None:
        return None
    return p - (lam if o.regression else 0.0)


def graded_score(o: Outcome) -> float | None:
    p = partial(o)
    if p is None:
        return None
    return 0.0 if o.regression else p


@lru_cache(maxsize=1)
def _coverage() -> dict:
    return json.loads(COVERAGE_FILE.read_text(encoding="utf-8")) if COVERAGE_FILE.exists() else {}


def requirements_of(task_id: str) -> list[dict]:
    """Sub-requirements of a composite task that have detecting tests: [{'id', 'part', 'tests': [...]}]."""
    out = []
    for r in _coverage().get(task_id, {}).get("requirements", []):
        tests = sorted(r.get("detecting_tests") or {})
        if r.get("covered") and tests:
            out.append({"id": r["requirement_id"], "part": r["part"], "tests": tests})
    return out


def unverified_requirements_of(task_id: str) -> list[str]:
    """Sub-requirements for which no detecting test is recorded; they cannot enter the requirement reward."""
    return [r["requirement_id"] for r in _coverage().get(task_id, {}).get("requirements", [])
            if not (r.get("covered") and r.get("detecting_tests"))]


def requirement_status(o: Outcome, task_id: str) -> dict[str, bool] | None:
    """Per sub-requirement: do all of its detecting tests pass? None if the task has no requirement map."""
    reqs = requirements_of(task_id)
    if not reqs:
        return None
    tests = {} if (o.no_test_run or o.tests is None) else o.tests
    return {r["id"]: all(tests.get(t) == "passed" for t in r["tests"]) for r in reqs}


def requirement(o: Outcome, task_id: str) -> float | None:
    if not o.is_model_outcome:
        return None
    st = requirement_status(o, task_id)
    if st is None:
        return None
    return sum(st.values()) / len(st)


def compute(reward_type: str, o: Outcome, task_id: str | None = None, lam: float = 1.0) -> float | None:
    if reward_type == "binary":
        return binary(o)
    if reward_type == "partial":
        return partial(o)
    if reward_type == "regression_aware":
        return regression_aware(o, lam)
    if reward_type == "graded_score":
        return graded_score(o)
    if reward_type == "requirement":
        if task_id is None:
            raise ValueError("the requirement reward needs task_id")
        return requirement(o, task_id)
    raise ValueError(f"unknown reward type {reward_type!r}; choose one of {REWARD_TYPES}")


def all_rewards(o: Outcome, task_id: str, lam: float = 1.0) -> dict[str, float | None]:
    return {t: compute(t, o, task_id, lam) for t in REWARD_TYPES}
