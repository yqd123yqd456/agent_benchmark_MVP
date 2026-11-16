# Round 5: remaining hard-tier single-PR candidates (pool exhaustion attempt)

Prepared 2026-11-16 in a cloud container (4 vCPU, 15 GB). No model was run in this round.

## What "the pool" is

The pool is fixed in `tasks/rounds/r5_hardpool.json` (generator: `tasks/rounds/r5_pool.py`,
upstream `origin/main` commit and creation time are stored in the file). It is the set of merged
2026 sqlglot PRs that pass every existing filter of `tasks/select_round.py` for the hard tier and
are not yet a single-PR task. "Exhausting the pool" refers to this set only. It is not a claim
about all hard problems in sqlglot.

| Stage | Count | Meaning |
|---|---|---|
| candidates | 1123 | merged 2026 PRs changing only `sqlglot/**.py` and `tests/**` (`tasks/list_candidates.py`) |
| hard by size | 204 | 51–150 changed source lines, or ≥ 3 source files with ≥ 25 lines |
| − not fix/feat, or `!` | −100 | upstream marks intentional behaviour changes with `!` |
| − referenced by a later commit | −4 | possible follow-up fix or revert |
| − rewrites test lines, or < 6 added | −34 | |
| hard after filters | 66 | |
| − already a single-PR task | −21 | 6 from round 3 (5 + 1 spare), 15 from round 4 |
| **pool of this round** | **45** | |

Numbers quoted earlier and what they were:

- **204**: hard by size, before any other filter.
- **57**: the `pool_hard` figure printed by `select_round.py` while round 4 was being selected. It is
  the same 66 minus the PRs excluded on that command line: the 6 round-3 hard tasks, 8588 and 8896
  (already built at that moment) and 8524.
- **45**: 66 minus the 21 hard-tier PRs that are single-PR tasks today. 8524 is in the pool again:
  it was only set aside by hand in rounds 3 and 4, not removed by a filter.

Order: `random.Random(20261115).shuffle` of the pool in candidate-file order, the shuffle that
`select_round.py` uses. PR descriptions and linked issues were not available on this machine
(GitHub API and web access to tobymao/sqlglot are refused here), so the "linked issue first"
ranking of round 3 could not be applied. Nothing was hand-picked: every pool member was queued in
this order (`tasks/rounds/r5_build_order.txt`).

## Overlap with composite tasks

11 pool members are also members of a round-4 composite window (`composite_overlap` in the pool
and ledger files). A model result on such a single-PR task and on the window that contains the PR
are not independent samples and must not be pooled as such.

## Build and admission gate

Each candidate: `python3 tasks/build_task.py --repo-dir .cache/sqlglot --pr <N> --runs 2 --base-runs 2 --workers 2`,
two builds at a time, 1500 s timeout per build. Logs: `logs/cloud/r5_hardsingle_build/`.

A candidate is `validated` only if all of these hold (`tasks/rounds/r5_ledger.py`):

1. the build finished with exit code 0, with 2 base runs and 2 reference runs;
2. at least one FAIL_TO_PASS test; no test with different results between repeated runs;
3. both reference runs pass completely; a `reference_not_passing` entry is tolerated only if it is
   the base run's collection-error record (`::tests.<module>`), which is not a reference failure;
4. a prompt exists and every example in `<id>.examples.json` was executed in the task image:
   normal examples fail on the base state and hold with the reference, preserved-behaviour
   examples hold in both (`hidden/<id>/prompt_examples_check.json`);
5. the prompt author's notes say that an added test checks the new behaviour and do not recommend
   exclusion.

Not checked for any task: an independent second solution, adversarial patches, a human reading of
the prompt, whether every key requirement has an assertion (the notes record this per task as the
drafter's reading only). "Reference passes" is therefore necessary, not sufficient, evidence.

Tasks are kept regardless of expected difficulty, patch size or need for an interface contract.
No model result was used for any keep/exclude decision.

## Prompts

Drafted by AI assistants (five parallel sub-agents, one PR list each, plus spot checks by the
coordinating assistant) from the squashed commit message, the reference patch and the added tests.
**No PR description or issue text was used, and no human has reviewed the prompts.** Rules:
`r3_selection.md` version 2 plus rule 6 of `r4_hardsingle_selection.md` (interface contract).
Per task, `tasks/rounds/r5_notes/pr<N>.json` records the interface items stated in the prompt,
assertions that look like reference-implementation detail (stated in the prompt anyway and flagged
for review), exact-string risks, and a keep / review / exclude recommendation.

Collection-induced FAIL_TO_PASS: where a hidden test file imports a name that does not exist on
the base state, the whole file fails to import on base and all its tests become FAIL_TO_PASS.
These tasks are marked `collection_induced_f2p` and `partial_score_reliable: false` in the ledger;
use `resolved` only for them.

## Result

The round was stopped by the user after 23 validated tasks; the pool was **not** exhausted.

| Status | Count |
|---|---|
| pool | 45 |
| build attempted | 31 |
| validated | 23 |
| excluded | 2 |
| pending verification (built, prompt notes or example check unfinished) | 6 |
| blocked | 0 |
| not attempted | 14 |

### Validated tasks (`tasks/rounds/r5_hardsingle.txt`, pool order)

| # | PR | fix date | subject | src lines / files | F2P | P2P | examples | flags |
|---|---|---|---|---|---|---|---|---|
| 1 | 8682 | 2026-10-20 | fix(starrocks): parse map{...} literals as maps [CLAUDE] ( | 43 / 3 | 2 | 1376 | 8/8 | composite: w8679_8682 |
| 3 | 8524 | 2026-10-07 | fix(duckdb): preserve Spark array slice length (#8524) | 37 / 3 | 2 | 1313 | 7/7 | review |
| 4 | 7187 | 2026-03-02 | fix(duckdb): fix IGNORE NULLS in AGG FUNC (#7187) | 36 / 3 | 1 | 1048 | 6/6 | - |
| 5 | 7188 | 2026-03-04 | feat(duckdb): Add transpilation support for ARRAY_SLICE fu | 42 / 3 | 1 | 1049 | 5/5 | - |
| 6 | 6814 | 2026-01-20 | feat(starrocks): add support for ROLLUP index property (#6 | 50 / 3 | 1 | 994 | 6/6 | composite: w6807_6814 |
| 8 | 8202 | 2026-08-19 | fix(qualify): resolve snowflake positional column refs (#8 | 132 / 3 | 3 | 1224 | 8/8 | composite: w8208_8202; review |
| 9 | 7584 | 2026-05-07 | Fix: Parametrized bigdecimal mapping was being concatenate | 81 / 4 | 1 | 1102 | 7/7 | - |
| 10 | 8246 | 2026-08-24 | fix(parser, optimizer): support starrocks GENERATE_SERIES  | 56 / 5 | 3 | 1233 | 8/8 | - |
| 11 | 8694 | 2026-10-26 | fix(optimizer): annotate struct-valued subqueries and row  | 100 / 2 | 2 | 1421 | 8/8 | composite: w8795_8694 |
| 13 | 9075 | 2026-11-13 | fix(oracle): keep VARIANCE and VAR_SAMP apart (#9075) | 40 / 8 | 1 | 1553 | 8/8 | - |
| 14 | 7398 | 2026-03-26 | feat(snowflake): support DROP ICEBERG TABLE (#7398) | 25 / 4 | 1 | 1067 | 6/6 | - |
| 15 | 7463 | 2026-04-07 | fix(bigquery): parse MODEL-first AI/ML GENERATE signatures | 68 / 3 | 1 | 1073 | 7/7 | - |
| 16 | 6728 | 2026-01-14 | feat(duckdb): Add transpilation support for NEXT_DAY funct | 72 / 1 | 2 | 990 | 6/6 | composite: w6728_6679; review |
| 18 | 6671 | 2026-01-07 | feat(snowflake): support out of range values for DATE_FROM | 46 / 3 | 1 | 977 | 8/8 | composite: w6650_6671; review |
| 19 | 8674 | 2026-10-19 | fix(bigquery): correct percentile and distinct-array trans | 32 / 3 | 4 | 1367 | 8/8 | composite: w8667_8674; review |
| 20 | 7457 | 2026-04-06 | feat(bigquery): support AI.FORECAST function (#7457) | 61 / 3 | 1 | 1072 | 5/5 | - |
| 21 | 8897 | 2026-11-04 | fix(parser): support TABLE query shorthand (#8897) | 52 / 6 | 4 | 1463 | 8/8 | - |
| 23 | 7069 | 2026-02-16 | feat(duckdb): Add transpilation support for NULLs in ARRAY | 28 / 3 | 1 | 1028 | 4/4 | review |
| 24 | 8068 | 2026-08-10 | feat(trino): parse CASE routine statements [CLAUDE] (#8068 | 51 / 4 | 1 | 1200 | 6/6 | - |
| 25 | 7141 | 2026-02-25 | feat(clickhouse): support JSON type arguments (#7141) | 39 / 3 | 1 | 1037 | 8/8 | - |
| 26 | 8122 | 2026-08-11 | feat(trino): parse WHILE/DO/END WHILE routine statements [ | 27 / 3 | 1 | 1203 | 5/5 | - |
| 29 | 7442 | 2026-04-02 | Feat: add `Expr.pipe` and `Expr.apply` methods (#7442) | 59 / 3 | 1 | 1070 | 6/6 | review |
| 30 | 8574 | 2026-10-09 | fix(parser): allow SEARCH + CYCLE and CYCLE TO ... DEFAULT | 43 / 3 | 2 | 1327 | 7/7 | - |

All 23 passed the acceptance pass run after the queue was stopped (`logs/cloud/r5_hardsingle_build/acceptance.json`): required files present, 2 base and 2 reference runs, hidden material byte-identical to what the upstream clone produces (`build_task.py --image-only`), and every prompt example executed again in the task image.

- Overlap with a composite window: 7 tasks (8682, 6814, 8202, 8694, 6728, 6671, 8674).
- Collection-induced FAIL_TO_PASS: none.
- Flagged for human review by the prompt drafter (7):
  - 8524: Behaviour tests present and all 12 hidden outputs derivable from the 3 stated forms, but the task is mostly reproducing prescribed output strings; a human should confirm that giving the CASE template literally is acceptable.
  - 8202: Derivable from the prompt, but the expected outputs are a long list of policy decisions; prompt is necessarily close to a specification of the reference behaviour.
  - 6728: All hidden assertions are exact strings of an arbitrary formulation; solvable only because the prompt spells the template out.
  - 6671: Fully derivable, but low discovery content once the template is stated; difficulty lies only in keeping other source dialects on MAKE_DATE.
  - 8674: All assertions are covered, but two exact output strings and one message are reference choices that had to be given literally; a human should confirm that giving them is acceptable.
  - 7069: Derivable, but essentially template reproduction (2 added assertions with the same pattern + 1 identity).
  - 7442: Fully specified but very easy (interface is the whole task); keep only if trivial tasks are wanted in the set.

### Not validated

| # | PR | status | reason |
|---|---|---|---|
| 2 | 8809 | pending_verification | built: base fails and reference passes in 2 + 2 runs, no flaky test; prompt drafted and all its examples executed OK; drafter's notes file was not written yet, so gate item 5 is unchecked; task files removed after the stop; rebuild needed |
| 7 | 8919 | pending_verification | built: base fails and reference passes in 2 + 2 runs, no flaky test; prompt drafted and all its examples executed OK; drafter's notes file was not written yet, so gate item 5 is unchecked; task files removed after the stop; rebuild needed |
| 12 | 8029 | pending_verification | built: base fails and reference passes in 2 + 2 runs, no flaky test; prompt drafted and all its examples executed OK; drafter's notes file was not written yet, so gate item 5 is unchecked; task files removed after the stop; rebuild needed |
| 17 | 7704 | pending_verification | built: base fails and reference passes in 2 + 2 runs, no flaky test; prompt drafted and all its examples executed OK; drafter's notes file was not written yet, so gate item 5 is unchecked; task files removed after the stop; rebuild needed |
| 22 | 8123 | pending_verification | built: base fails and reference passes in 2 + 2 runs, no flaky test; prompt drafted and all its examples executed OK; drafter's notes file was not written yet, so gate item 5 is unchecked; task files removed after the stop; rebuild needed |
| 27 | 8609 | pending_verification | built: base fails and reference passes in 2 + 2 runs, no flaky test; prompt drafted and all its examples executed OK; drafter's notes file was not written yet, so gate item 5 is unchecked; task files removed after the stop; rebuild needed |
| 28 | 8874 | excluded | reference state does not pass: 4 tests fail in both base runs and both reference runs (tests.dialects.test_postgres.TestPostgres::test_is_precedence, tests.dialects.test_sqlite.TestSQLite::test_is_precedence, tests.test_parser.TestParser::test_is_precedence, tests.test_optimizer.TestOptimizer::test_simplify); they are unrelated to this PR's one FAIL_TO_PASS test |
| 31 | 7410 | excluded | no FAIL_TO_PASS test; reference state does not pass: tests.dialects.test_duckdb.TestDuckDB::test_udf fails in both reference runs in this environment |
| 32 | 8797 | not_attempted | build interrupted when the round was stopped; partial output removed |
| 33 | 6991 | not_attempted | build interrupted when the round was stopped; partial output removed |
| 34 | 8606 | not_attempted | round stopped by the user before this candidate was built |
| 35 | 8974 | not_attempted | round stopped by the user before this candidate was built |
| 36 | 8835 | not_attempted | round stopped by the user before this candidate was built |
| 37 | 8722 | not_attempted | round stopped by the user before this candidate was built |
| 38 | 7736 | not_attempted | round stopped by the user before this candidate was built |
| 39 | 8759 | not_attempted | round stopped by the user before this candidate was built |
| 40 | 8130 | not_attempted | round stopped by the user before this candidate was built |
| 41 | 8779 | not_attempted | round stopped by the user before this candidate was built |
| 42 | 7170 | not_attempted | round stopped by the user before this candidate was built |
| 43 | 7560 | not_attempted | round stopped by the user before this candidate was built |
| 44 | 9026 | not_attempted | round stopped by the user before this candidate was built |
| 45 | 8235 | not_attempted | round stopped by the user before this candidate was built |

For candidates that are not validated, nothing was left in `hidden/`, `tasks/instances/` or `tasks/prompts/` (so `make_dataset.py` cannot pick them up). Draft prompts and examples written for them are kept in `tasks/rounds/r5_drafts/`, their notes in `tasks/rounds/r5_notes/`, their build logs in `logs/cloud/r5_hardsingle_build/`. Drafts of candidates whose build never ran were never executed.

## Scope

- These are filtered challenge tasks. They do not represent the distribution of everyday sqlglot
  PRs (median 10 changed lines; 46 % of all candidates carry `!` and are excluded by the filters).
- Task groups to keep apart in any report: hand-picked development tasks (rounds 1–3 and the 15 of
  round 4), composite windows (round 4), and this round's pool tasks (`r5_hardsingle.txt`).
- Related pairs inside the single-PR tasks: 7736 follows 7729 (UNPIVOT lineage); 8974 and 8978 are
  both Teradata attribute phrases. They are separate PRs but not independent topics.
