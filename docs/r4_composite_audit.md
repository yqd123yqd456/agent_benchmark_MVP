# Round 4 composite set: audit and corrections (2026-11-16)

Branch `claude/r4-composite-audit`. No model API was called. The audit was stopped early at the
user's request; unfinished items are listed under "Not done".

## What changed

| Item | Change |
|---|---|
| Grader 1.4 | A test that fails or errors and is in neither FAIL_TO_PASS nor PASS_TO_PASS (e.g. skipped during validation, or a file that no longer collects) now blocks `resolved`, unless it is on the task's explicit `known_failures` list. Unit tests: `eval/test_grade.py` (6 cases, pass). |
| Task admission | `tasks/build_task.py` now requires a FAIL_TO_PASS test, a clean reference (no failing test, no collection error) and passing supplementary tests; it was `bool(f2p)` only. |
| Build queue | `scripts/build_windows.sh` marks a task done only on success, so failed builds are retried; default is 2 base + 2 reference runs. |
| `sqlglot__w6987_6991` → task version 2 | Supplementary hidden tests added for the `VERSION()` parts (3 assertions taken from examples quoted in the prompt; basis in `tasks/acceptance/sqlglot__w6987_6991/README.md`). Agent input unchanged. |
| `sqlglot__w9026_9024` → retired, replaced by `sqlglot__w9020_9024` | The compiled-build-only `SELECT_KINDS` leak (PR 9026) is removed; its fix is part of the start state. New start state, reference patch, image, hidden tests and lists. It is a new task: old runs do not carry over. |
| `sqlglot__w8031_8018` | Stays excluded (reference state has a test collection error). |

## Sub-requirement coverage (`tasks/rounds/r4_composite_coverage.json`)

Method (`tasks/coverage_audit.py`): for each member PR, the reference state with that PR
reverted (three-way `git revert`; fallback: delete exactly the lines the PR added) is run against
the test files holding the task's FAIL_TO_PASS tests. "Covered" means that variant was buildable,
not broken, and failed at least one FAIL_TO_PASS test. Only target-test files were run for these
variants, so this is evidence about FAIL_TO_PASS detection, not a full grading run.

Result for the 14 current tasks (75 requirements; an earlier version of this file said 80, a counting error): 70 covered by an executed omission variant, 0 not covered, 5 with assertion-level evidence only (see below).

Before the corrections, 3 requirements were not covered: both `VERSION()` parts of `w6987_6991`
(a patch omitting them was accepted) and the compiled-build leak of `w9026_9024`. After the
corrections the omission variants for the `VERSION()` parts are rejected.

Not separable by `git revert` (no executed omission variant). For each of the five, the upstream hidden test asserts the same input/output as a prompt example that was executed and fails on the start state; four of them have a dedicated FAIL_TO_PASS test method added by that PR alone. This is recorded as `assertion_evidence_only` in the coverage file, not as covered:

| Requirement | PR |
|---|---|
| `w6768_6761` part 1 | 6768 (`SEC` type annotation) |
| `w6650_6671` part 2 | 6640 (`UNIFORM` transpilation) |
| `w8679_8682` parts 1 and 3 | 8679 (StarRocks `PIVOT`), 8686 (MySQL XOR/OR/AND precedence) |
| `w8795_8694` part 1 | 8795 (DuckDB quoted variable names) |

## Validation status per task

Re-validated under the new admission rule with 2 base + 2 reference runs: `w6650_6671`,
`w6768_6761`, `w6807_6814`, `w6987_6991` (v2), `w7108_7115`, `w8208_8202`, `w8667_8674`,
`w8679_8682`, `w9020_9024`. All valid, clean reference, no unstable test.

Re-validated later with 2 base + 2 reference runs (valid, clean reference): `w7792_7794`, `w8778_8788`.

Still on the earlier validation (1 base + 2 reference runs, old admission rule): `w8874_8859`,
`w8795_8694`, `w6728_6679` (their re-validation was interrupted and not completed).

## Not done

- 5 tasks not re-validated with two base runs (above).
- 5 requirements without omission evidence (above). Acceptance tests for them were drafted from
  the prompt examples but not built or validated, so they are not included.
- Prompt fairness: only an automatic scan for file paths, private function names and line
  references was run (no hits). Parts where hidden tests assert exact class names or long
  normalized SQL were not reviewed one by one.
- No full-grader run of the omission variants; no end-to-end test of grader 1.4 beyond unit tests.
- Results graded with grader ≤ 1.3 were not re-graded.

## Comparability

- Old and new results are comparable for the 12 tasks whose prompt, start state and hidden tests
  are unchanged; grader 1.4 can only turn a former `resolved` into `regression`.
- `w6987_6991` v2: same agent input; existing patches can be re-graded, results labelled v2.
- `w9020_9024`: new task; needs new model runs.
- PR 7796 is a member of `w7792_7794` and also a single development task
  (`sqlglot__pr7796`). A final set must exclude overlaps by underlying PR, not by task id.

## Reporting notes

The main metric stays `resolved`. `score` is the share of FAIL_TO_PASS tests passing (0 on any
regression); it is not a share of sub-requirements. Report 4-, 5-, 6- and 8-PR tasks
separately, and describe them as multi-change tasks built from consecutive real PRs; a lower
pass rate on larger groups does not by itself show harder reasoning.

## Commands

```bash
cd eval && python3 -m unittest test_grade.py
```
```bash
python3 tasks/build_task.py --repo-dir .cache/sqlglot --window 9020 9024 --base-runs 2 --runs 2
```
```bash
python3 tasks/coverage_audit.py --out tasks/rounds/r4_composite_coverage.json --ids sqlglot__w6987_6991
```
Finish the re-validation of the remaining five tasks:
```bash
scripts/build_windows.sh tasks/rounds/r4_rebuild_order.txt logs/cloud/r4_rebuild
```
Next pilot (real models; composite list, step limit 150):
```bash
scripts/round4_start.sh
```
