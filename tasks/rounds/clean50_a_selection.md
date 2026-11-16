# clean50 batch A: selection record

Scope: 20 single-PR development tasks, 8 easy + 12 mid, in two categories decided by the main
user-visible behaviour of the PR: A1 parsing / syntax / identifiers / type-name recognition (10) and
A2 SQL generation and cross-dialect transpilation (10). These are development tasks; they are not
a held-out benchmark. No model was run to choose or keep any task.

## Candidate pool (`tasks/select_clean50_a.py`, seed 20261116)

Input: 1123 merged 2026 PRs that change only `sqlglot/**.py` and `tests/**`. Pool after the filters: 104
(A1/easy: 27, A1/mid: 32, A2/easy: 19, A2/mid: 26).

| Dropped because | PRs |
|---|---|
| breaking marker (!) | 504 |
| optimizer/executor/lineage/schema | 90 |
| fewer than 6 added test lines | 65 |
| not fix/feat | 63 |
| PR already used: existing single task | 58 |
| size outside easy/mid | 50 |
| changes or removes existing test lines | 49 |
| PR already used: member of composite window | 40 |
| added tests assert internals / logs / exceptions | 35 |
| subject matches neither category | 30 |
| main point is an error/crash (other batch) | 16 |
| referenced by a later commit | 10 |
| no linked issue and PR description under 150 characters | 6 |
| fixture-driven test (optimizer-style) | 3 |

Size labels use the line count of `tasks/list_candidates.py` (added + deleted lines under `sqlglot/`):
easy = at most 10 lines in one source file; mid = at most 50 lines, excluding changes with at least
3 source files and at least 25 lines. They describe the size of the reference change, not measured difficulty.

Draw per (category, size): PRs with a linked issue first, then first-half-2026 PRs, then a seeded shuffle;
at most 2 per dialect/area within a category and 2 per month within a stratum. The first 4 easy and 6 mid
of each category were taken; a later-ranked PR replaced a drawn one only for the reasons listed below.

## Manual decisions (made from the PR text, the hidden tests and executed examples; no model results)

| PR | Stratum | Decision | Reason |
|---|---|---|---|
| 7488 | A1 easy | replaced by 7450 | hidden tests contain no meaningful case beyond what the statement must quote (one `validate_all`, same patterns, different literals) |
| 7441 | A1 mid | replaced by 7929 | upstream fix rewrites every parenthesized PRAGMA to an assignment (`PRAGMA table_info(users)` -> `PRAGMA table_info = users`), a questionable reference behaviour; same feature area as the existing task pr9088 |
| 8544 | A1 mid | skipped | PR appeared in an earlier (discarded) composite shortlist; excluded to keep composite and single pools disjoint |
| 6841 | A1 mid | skipped | same feature (Postgres function parameter modes) as the existing task pr6876 |
| 7055 | A1 mid | skipped | mis-classified by the title heuristic; it is a transpilation change |
| 7957 | A2 easy | skipped | JSON-path serialisation, not SQL generation or cross-dialect transpilation |
| 9029 | A2 mid | replaced by 9023 | 6 of 19 hidden assertions expect `UnsupportedError`; exception-type requirements belong to the other batch |
| 7551 | A2 mid | replaced by 7417 | only 2 of 8 hidden assertions fail on the start state and the statement would have to quote all hidden cases |
| 7808 | A2 mid | skipped | PR appeared in an earlier (discarded) composite shortlist |
| 9072 | A2 mid | skipped as replacement | would be the third November task in its stratum (cap 2 per month) |
| 8233 | A2 easy | spare, not used | issue and PR description state a different expected output than the merged tests |
| 8507 | A2 mid | spare, not used | hidden tests barely go beyond the quoted cases |
| 8463 | - | not in pool | priority-review candidate from the old shortlist; its tests are fixture-driven optimizer tests, outside both categories |
| 7929 | A1 mid | used | priority-review candidate from the old shortlist; in the pool, not a duplicate, validated like every other task |

Borderline category calls kept in this batch: 7314 and 8938 crash on the start state, but their statements and
hidden tests are about the generated SQL, not about raising or handling an error.

## Prompt process

Statements were drafted by AI assistants from the linked issue and the PR description, then checked against the hidden
tests for sufficiency (rules: behaviour only, exact SQL stated wherever the tests compare exact strings, at most two
examples per output pattern, preserved behaviour named). Every quoted example was executed on the start state and with
the reference patch (`hidden/<id>/prompt_examples_check.json`). No human has reviewed the statements yet.

## Selected tasks (all validated; details in `clean50_a.json`)

| Task | PR | Cat. | Size | Fix date month | Area | Lines / files | F2P | P2P | Base image | Examples (bug / kept) | Issue |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `sqlglot__pr7395` | [7395](https://github.com/tobymao/sqlglot/pull/7395) | A1 | easy | 2026-03 | bigquery | 2 / 1 | 1 | 1064 | py312-legacy | 3 / 1 | yes |
| `sqlglot__pr7450` | [7450](https://github.com/tobymao/sqlglot/pull/7450) | A1 | easy | 2026-04 | bigquery | 1 / 1 | 1 | 1071 | py312-legacy | 2 / 1 | yes |
| `sqlglot__pr7597` | [7597](https://github.com/tobymao/sqlglot/pull/7597) | A1 | easy | 2026-05 | parser | 3 / 1 | 1 | 1101 | py312-legacy | 2 / 2 | yes |
| `sqlglot__pr7760` | [7760](https://github.com/tobymao/sqlglot/pull/7760) | A1 | easy | 2026-06 | parser | 7 / 1 | 2 | 1117 | py312-legacy | 3 / 1 | yes |
| `sqlglot__pr7136` | [7136](https://github.com/tobymao/sqlglot/pull/7136) | A1 | mid | 2026-02 | exasol | 38 / 1 | 2 | 1034 | py312-legacy | 3 / 1 | no |
| `sqlglot__pr7514` | [7514](https://github.com/tobymao/sqlglot/pull/7514) | A1 | mid | 2026-04 | doris | 20 / 3 | 2 | 1082 | py312-legacy | 2 / 2 | yes |
| `sqlglot__pr7680` | [7680](https://github.com/tobymao/sqlglot/pull/7680) | A1 | mid | 2026-05 | mysql | 32 / 2 | 1 | 1109 | py312-legacy | 2 / 1 | yes |
| `sqlglot__pr7786` | [7786](https://github.com/tobymao/sqlglot/pull/7786) | A1 | mid | 2026-06 | exasol | 7 / 2 | 1 | 1123 | py312-legacy | 2 / 2 | no |
| `sqlglot__pr7929` | [7929](https://github.com/tobymao/sqlglot/pull/7929) | A1 | mid | 2026-07 | mysql | 36 / 1 | 1 | 1139 | py312-legacy | 2 / 1 | yes |
| `sqlglot__pr8733` | [8733](https://github.com/tobymao/sqlglot/pull/8733) | A1 | mid | 2026-10 | oracle | 12 / 1 | 1 | 1397 | py312 | 2 / 2 | yes |
| `sqlglot__pr6884` | [6884](https://github.com/tobymao/sqlglot/pull/6884) | A2 | easy | 2026-01 | postgres | 8 / 1 | 2 | 1006 | py312-legacy | 2 / 2 | yes |
| `sqlglot__pr6928` | [6928](https://github.com/tobymao/sqlglot/pull/6928) | A2 | easy | 2026-02 | dremio | 2 / 1 | 1 | 1010 | py312-legacy | 2 / 2 | yes |
| `sqlglot__pr7314` | [7314](https://github.com/tobymao/sqlglot/pull/7314) | A2 | easy | 2026-03 | snowflake | 2 / 1 | 1 | 1060 | py312-legacy | 2 / 2 | yes |
| `sqlglot__pr8267` | [8267](https://github.com/tobymao/sqlglot/pull/8267) | A2 | easy | 2026-08 | sqlite | 1 / 1 | 1 | 1239 | py312-legacy | 2 / 2 | yes |
| `sqlglot__pr7394` | [7394](https://github.com/tobymao/sqlglot/pull/7394) | A2 | mid | 2026-03 | duckdb | 29 / 1 | 1 | 1068 | py312-legacy | 2 / 2 | no |
| `sqlglot__pr7417` | [7417](https://github.com/tobymao/sqlglot/pull/7417) | A2 | mid | 2026-03 | duckdb | 22 / 4 | 1 | 1069 | py312-legacy | 2 / 2 | no |
| `sqlglot__pr7778` | [7778](https://github.com/tobymao/sqlglot/pull/7778) | A2 | mid | 2026-06 | presto | 8 / 3 | 1 | 1119 | py312-legacy | 2 / 1 | yes |
| `sqlglot__pr8843` | [8843](https://github.com/tobymao/sqlglot/pull/8843) | A2 | mid | 2026-10 | sqlite | 37 / 1 | 2 | 1443 | py312 | 3 / 1 | yes |
| `sqlglot__pr8938` | [8938](https://github.com/tobymao/sqlglot/pull/8938) | A2 | mid | 2026-11 | redshift | 13 / 2 | 1 | 1479 | py312 | 2 / 1 | yes |
| `sqlglot__pr9023` | [9023](https://github.com/tobymao/sqlglot/pull/9023) | A2 | mid | 2026-11 | postgres | 16 / 1 | 2 | 1528 | py312 | 3 / 1 | yes |

Months: {'2026-01': 1, '2026-02': 2, '2026-03': 4, '2026-04': 2, '2026-05': 2, '2026-06': 3, '2026-07': 1, '2026-08': 1, '2026-10': 2, '2026-11': 2}. First half of 2026: 14 of 20.
Areas: {'bigquery': 2, 'parser': 2, 'exasol': 2, 'mysql': 2, 'postgres': 2, 'sqlite': 2, 'duckdb': 2, 'doris': 1, 'oracle': 1, 'dremio': 1, 'snowflake': 1, 'presto': 1, 'redshift': 1}.
With a linked issue: 16 of 20.

## Entry checks applied to every task (`tasks/clean50_a_finalize.py`)

All 20 tasks pass all of these; a task that fails one is not added to the manifest.

- 2 base + 2 reference validation runs in fresh, network-less containers under grader 1.4; target
  tests fail on the start state and pass with the reference; reference state has no failing test;
  no unstable test; no collection error in any run.
- FAIL_TO_PASS tests all live in the test files changed by the PR (no inflation by a file that fails to import).
- Image check: one git commit, `sqlglot` imported from `/testbed`, no pip-installed sqlglot; hidden
  tests and the reference patch are outside the image.
- Every example quoted in the statement executed: bug examples fail on the start state and hold with
  the reference; preserved-behaviour examples (`holds_on_base`) hold on both.
- Empty patch: grader category `empty_patch`, not resolved.

Not done: the full grader self-check was not repeated for this batch (grader code is unchanged, version 1.4,
unit tests in `eval/test_grade.py`); no human review of the statements.

## Functional coverage audit on four tasks (`tasks/clean50_a_coverage_audit.py`)

Graded by the real grader; raw outputs in `validation/clean50_a/coverage/`.

| Task | Stratum | Patch | Expected | Result |
|---|---|---|---|---|
| pr7597 | A1 easy | parses only the first JOIN after the subquery, not a chain | rejected | rejected, `functional_fail` (target 0/1, no regression) |
| pr7597 | A1 easy | valid fix written as an explicit loop instead of the reference's helper | accepted | resolved |
| pr6884 | A2 easy | adds `ON TRUE` only for CROSS APPLY (the quoted example), not OUTER APPLY | rejected | rejected, `functional_fail` (0/2) |
| pr7778 | A2 mid | reference without the Presto entry (Presto/Trino would lose the function) | rejected | rejected, `functional_fail` (0/1) |
| pr7778 | A2 mid | valid fix with another class name, string-built CAST and a lambda | accepted | resolved |
| pr7514 | A1 mid | reference without the StarRocks part | rejected | rejected, `functional_fail` (1/2) |

Every rejection comes from a target assertion with zero regressions, not from a broken build.
Alternative valid fixes were written for two tasks only; for the other 18 tasks acceptance of a
different valid implementation is unverified.

## Reproduce

```bash
python3 tasks/select_clean50_a.py --out tasks/rounds/clean50_a_pool.json
```
```bash
scripts/clean50_a_build.sh tasks/rounds/clean50_a_build_order.txt
```
```bash
python3 tasks/clean50_a_finalize.py --ids $(cat tasks/rounds/clean50_a.txt)
```
```bash
python3 tasks/clean50_a_coverage_audit.py
```
Dataset for mini-swe-agent (same format as earlier rounds):
```bash
python3 tasks/make_dataset.py --name clean50_a --ids $(cat tasks/rounds/clean50_a.txt)
```
