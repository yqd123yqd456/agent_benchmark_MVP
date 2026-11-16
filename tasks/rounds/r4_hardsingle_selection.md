# Round 4 hard single tasks: selection record

Purpose: 15 hard-tier tasks from large reference changes (51–150 changed lines, or at least 3
files), aimed at the two kinds of PR that round 3 excluded: optimizer/executor policy changes and
PRs whose hidden tests assert internal classes or argument names. Prepared 2026-11-16 in a cloud
container (4 vCPU). No model was run on these tasks.

## Sources

1. Starting points given in the task: PRs 8896, 8588, 7690, 8995, 8972. These are the hard
   candidates that `r3_selection.md` excluded because a behaviour-only prompt could not determine
   the hidden assertions. Here the prompt states the asserted internals (8896, 8588, 7690) or the
   policy itself (8995, 8972) explicitly.
2. The other ten were taken from the hard tier printed by

   ```bash
   python3 tasks/select_round.py --repo-dir .cache/sqlglot --candidates <candidates_2026.jsonl> --pr-meta <empty file> --exclude <all existing instances> 8524 --per-tier 60 --per-area 6
   ```

   Differences from round 3 that affect the ranking:
   - **No PR metadata was available** (`tasks/fetch_pr_meta.py` needs the GitHub search API, which
     this container cannot reach). The `--pr-meta` file was empty, so no candidate counts as
     having a linked issue and the order inside the tier is the seeded shuffle only (seed
     20261115). Pool: 1123 candidates, 323 after filters, 57 hard.
   - The candidate list was regenerated with `tasks/list_candidates.py` from a clone made on
     2026-11-15; it has 1123 entries, the same number as in round 3.
   - Excluded: every PR that already has a file in `tasks/instances/` and 8524 (listed in
     `r3_selection.md` as excluded and not among the starting points).

   From the 30 hard candidates printed, ten were picked by reading the added tests, preferring
   optimizer, executor and lineage changes and tests that assert internals:
   7549, 8026, 8321, 8395, 7729, 7280, 7990, 7630, 7796, 8978.
   Not picked (not built, not read beyond the title): 8682, 6814, 7410, 7584, 8674, 6671, 7704,
   7457, 8809, 6728, 9026, 7069, 7170, 8123, 7398, 7141, 8068, 7463. These are syntax-support or
   transpilation tasks of the kind round 3 already covers; 9026 touches 18 files for compiled
   builds, which the task image does not have.

The instruction "do not use the PRs listed above" was read as: do not reuse PRs that are already
development tasks. The five starting points were used as instructed.

## Prompt rules

Rules 1–5 of `r3_selection.md` (version 2), with one addition:

6. Interface contract. Every internal name that a hidden test asserts (expression classes,
   argument names, module and function names, keyword arguments) is stated in the prompt under
   "Interface contract". For the two optimizer policy tasks (8995, 8972) the decision rule that
   the fixtures encode is stated in full, because the expected outputs cannot be derived from a
   shorter description. This gives away what to decide, not where or how to implement it.

Consequence: rule 2 of round 3 ("behaviour only") does not hold for these tasks. They measure
implementing a stated contract in a large code base, not discovering the contract.

All prompts were drafted by an AI assistant from the PR title, the commit message, the reference
patch and the added tests. PR descriptions and linked issues were **not** available (see above),
so rule 1 of round 3 could not be followed. No human has reviewed them.

## Tasks

Build command for every task: `python3 tasks/build_task.py --repo-dir .cache/sqlglot --pr <N> --base-runs 1 --runs 2`
(with `--workers 2` because two to four builds ran concurrently). Example check:
`python3 tasks/verify_prompt_examples.py --instance-id sqlglot__pr<N>`; results are in
`hidden/<id>/prompt_examples_check.json`.

<!-- results:start -->
| PR | fix date | kind | src lines / files | F2P | P2P | flaky | examples OK | status |
|---|---|---|---|---|---|---|---|---|
| 8896 | 2026-11-04 | internal args asserted | 36 / 6 | 1 | 1462 | 0 | 5/5 | done |
| 8588 | 2026-10-12 | internal classes/args asserted | 29 / 4 | 3 | 1337 | 0 | 8/8 | done |
| 7690 | 2026-05-29 | new class asserted | 101 / 3 | 1 | 1110 | 0 | 5/5 | done |
| 8995 | 2026-11-11 | optimizer policy (merge_subqueries) | 63 / 1 | 2 | 1502 | 0 | 7/7 | done |
| 8972 | 2026-11-10 | optimizer policy (qualify_columns) | 115 / 4 | 1 | 1498 | 0 | 8/8 | done |
| 7549 | 2026-04-23 | optimizer (qualify + annotate) | 76 / 2 | 1 | 1089 | 0 | 2/2 | done |
| 8026 | 2026-08-03 | optimizer, new module API asserted | 48 / 3 | 85 | 1074 | 0 | 4/4 | done |
| 8321 | 2026-09-14 | executor planning | 61 / 1 | 7 | 1250 | 0 | 4/4 | done |
| 8395 | 2026-09-19 | executor aggregates | 31 / 3 | 2 | 1264 | 0 | 4/4 | done |
| 7729 | 2026-06-10 | lineage | 69 / 1 | 2 | 1113 | 0 | 3/3 | done |
| 7280 | 2026-03-13 | generator policy | 83 / 2 | 1 | 1058 | 0 | 3/3 | done |
| 7990 | 2026-07-30 | parser, node class asserted | 135 / 5 | 1 | 1151 | 0 | 4/4 | done |
| 7630 | 2026-05-11 | parser, nested types | 75 / 7 | 3 | 1101 | 0 | 5/5 | done |
| 7796 | 2026-06-25 | parser + unsupported policy | 65 / 4 | 1 | 1124 | 0 | 3/3 | done |
| 8978 | 2026-11-11 | parser, new class asserted + optimizer/lineage checks | 63 / 4 | 3 | 1504 | 0 | 8/8 | done |

15 of 15 tasks are complete (built, base fails, reference passes twice, every prompt example checked). Their ids are in `tasks/rounds/r4_hardsingle.txt`. Build logs: `logs/cloud/r4_hardsingle_build/`.
<!-- results:end -->

## Notes per task

- **8026**: the hidden test file imports the new module at the top, so on the base state the
  whole `tests/test_optimizer.py` fails to import. All 85 tests of that file are FAIL_TO_PASS;
  84 of them pass as soon as `sqlglot.optimizer.journal` exists with the two function names. The
  partial score of this task is therefore close to 1 for a stub; use `resolved` only. The
  `reference_not_passing` entry in its spec is the base run's collection-error record, not a
  failing reference test (both reference runs: 1159 passed, 0 failed).
- **8995**, **8972**: the prompt contains the complete decision rule. Whether an agent that
  follows the stated rule reproduces every fixture line was not tested with an independent
  implementation; only the quoted examples were executed.
- **8978**: for the combined attribute list the prompt gives the one output that the hidden test
  asserts literally (`(NAMED result, TITLE 'Heading', FORMAT '999')`); for other orders the hidden
  tests only require that the generated SQL parses back to an equal tree, and the prompt says so.
- **8978**: the example for an invalid phrase (`(NAMED a, NAMED b)` raises `ParseError`) also
  raises on the base state, where every `NAMED` phrase fails to parse; it is marked `holds_on_base`.
- **8321**: the first draft of one example (`LIMIT 1 OFFSET 1`) also held on the base state by
  coincidence and was replaced.
- **8896**: one example first marked as preserved behaviour (`MIN(DISTINCT x, 2)` round trip)
  does not hold on the base state; the mark was removed.

## Known limits

- One base run per task (`--base-runs 1`), two reference runs. A test that is flaky on the base
  state would not be detected.
- `tasks/instances/<id>.json` is written by `build_task.py` at build time. For tasks whose prompt
  was written after the build, the `problem_statement` and `prompt_status` fields were filled
  afterwards from `tasks/prompts/<id>.md` with the same rule `build_task.py` uses; nothing else in
  those files was changed. `tasks/make_dataset.py` reads the prompt files directly.
- No equivalent-solution check and no adversarial patch was run on these tasks.
