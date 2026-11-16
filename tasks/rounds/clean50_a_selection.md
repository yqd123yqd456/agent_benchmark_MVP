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
