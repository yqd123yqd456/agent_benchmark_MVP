# A coding-agent benchmark from sqlglot pull requests — report

**Status on 2026-11-16: interim, not final.** The task manifest has 92 complete tasks and 8
pending slots; 216 of the 300 planned task × model records exist. Every number below is generated
from machine-readable results ([results/summary.md](results/summary.md),
[results/per_task.csv](results/per_task.csv)) and will change when the pending work lands. Items
that are not finished are marked *pending*. The step-by-step procedure is in
[PROCEDURE.md](PROCEDURE.md).

## 1. Scope and repository

The benchmark is built from [tobymao/sqlglot](https://github.com/tobymao/sqlglot), a Python SQL
parser and transpiler (MIT licence). The GitHub search API reported **5,078 merged pull requests**
on 2026-11-16 (`gh api "search/issues?q=repo:tobymao/sqlglot+is:pr+is:merged" -q .total_count`).
sqlglot suits the purpose because most PRs change behaviour that is observable as an exact output
string, come with tests, and the test suite runs in about one minute without network access.

## 2. Environment and harness

- **Images.** `environment/Dockerfile.base` pins the Python image by digest and the test
  dependencies by version (two sets: current, and a legacy set for commits before duckdb 2.0).
  `environment/Dockerfile.task` adds the source snapshot of the task's base commit as a
  one-commit git repository in `/testbed`. No upstream history, no PyPI copy of sqlglot, no hidden
  tests and no reference patch are in the image. Images are rebuilt from these files; they are not
  published to a registry.
- **Agent.** mini-swe-agent 2.4.6 with `bench/configs/sqlglot.yaml` (derived from its SWE-bench
  config). The agent container has no network, 1 CPU and 3 GB. Limits: 40 model calls and 900 s for
  single-PR tasks, 150 calls and 2400 s for composite tasks, 180 s per command, 1 USD per task.
- **Grading.** A new container from the task image; the model patch is restricted to `sqlglot/`
  (text filter, `git apply --include`, and a restore of anything else); hidden test files overwrite
  `tests/`; the full suite runs with a 900 s limit. Three stress tests are excluded for every task.
- **Execution.** Local rounds (`bench/round.py`) and a GitHub Actions matrix
  (`.github/workflows/bench-matrix.yml`, one task × model per runner). Infrastructure errors are
  retried and reported separately from model failures.

## 3. Task design

Each task has a starting state (base commit snapshot) and a prompt (an issue-style statement with
behaviour and examples, no file names). The reference solution is the upstream change.

| Group | Kind | Tasks | Model runs |
|---|---|---|---|
| Early development | one PR | 5 | scored |
| Tiered singles | one PR | 15 (5 easy, 5 mid, 5 hard by size of the reference change) | scored |
| Hard singles | one PR | 15 + 23 (rounds 4 and 5) | scored |
| Composites | 3–8 consecutive PRs as one task | 14 | scored |
| Clean easy/mid, batch A | one PR | 20 (8 easy, 12 mid) | *pending* |
| Clean easy/mid, batch B | one PR | 8 *pending* | *pending* |

The manifest ([tasks/manifest.json](tasks/manifest.json)) is generated from explicit rules
([tasks/selection_rules.json](tasks/selection_rules.json)), not from the directory content. Of 97
task instances, 92 are selected and 5 are excluded (three have no prompt, one composite has a
broken reference state, one composite was retired and replaced). Every task with scores for all
three models is in the set. A composite counts as one task.

**Overlap.** Eight single-PR tasks use a PR that is also a member of a selected composite task
(listed under `disclosed_overlaps` in the manifest). The two results of such a pair are not
independent. Section 5 reports the rates with and without these tasks.

**Development exposure.** The 72 scored tasks are not held out: all were run and inspected during
development, and the harder groups were added because the first tiered tasks were close to the
ceiling. The five early tasks were used to debug the grader, the runtime and the agent prompt, and
their prompts were written with the hidden tests in view. The 20 clean tasks have no recorded model
run. [tasks/HISTORY.md](tasks/HISTORY.md) lists every change, including one corrected and one
replaced composite task. Of the 92 prompts, 18 were hand-written, 5 hand-written from the hidden
tests and 69 drafted by AI; the round-5 and clean prompts were not reviewed by a human.

## 4. Scoring and validation

- **Resolved** (primary): every FAIL_TO_PASS test passes, every PASS_TO_PASS test passes, and no
  other test fails or errors (grader 1.4).
- **Score in [0, 1]**: 1 if resolved; otherwise the share of FAIL_TO_PASS tests passing, forced to
  0 on any regression. Empty or non-applying patches, limit stops and grading timeouts score 0.
  The score counts tests, not sub-requirements, and is unevenly weighted: 37 of the 72 scored tasks
  have a single FAIL_TO_PASS test, the others 2–13, and one has 85 that move together. It is
  reported separately and should not be read as partial progress.
- **Categories**: `resolved`, `functional_fail`, `regression`, `fail_and_regression`,
  `empty_patch`, `invalid_patch`, `eval_timeout` (model outcomes) and `infra_error`.

Validation actually performed:

| Check | Coverage |
|---|---|
| Base state fails, reference passes, recorded per task | all 92 selected tasks; 59 with 2 base + 2 reference runs, 33 with 1 base + 2 reference runs |
| Grader self-check with wrong variants (regression, missing fix, tampered tests, embedded `conftest.py`, non-applying patch, timeout, …) | 16–17 cases on each of the 5 early tasks (81/81, grader 1.0); 21/21 on one of them under grader 1.1; *pending* for a sample of the other tasks under grader 1.4 |
| Omission variants for composite sub-requirements | 70 of 75 executed and rejected; 5 with assertion-level evidence only |
| Equivalent but different correct solutions | **not tested for any task** |
| Unit tests of the grading function | 6 cases for grader 1.4 |
| Old records under the final grader | 121 records re-graded offline from stored per-test results; 0 changed category |

The self-check found and fixed one false accept (a patch that planted a `conftest.py`) before any
model run was graded.

## 5. Results (interim)

Conditions: `openai/gpt-6-luna`, `anthropic/claude-haiku-5-5`, `openai/gpt-5.4-mini`, one run per
task. Where a task × model has several eligible runs, the earliest is used, never the best
([configs/final_protocol.json](configs/final_protocol.json)). All 100 slots stay in the strict
denominator.

| Condition | Records with a valid score (of 100) | Resolved | Strict rate | Rate over valid (95 % interval) | Cost, USD | Agent time, s |
|---|---|---|---|---|---|---|
| gpt-6-luna | 72 | 55 | 0.55 | 0.76 (0.65–0.85) | 1.17 | 13,637 |
| claude-haiku-5-5 | 72 | 67 | 0.67 | 0.93 (0.85–0.97) | 1.97 | 11,568 |
| gpt-5.4-mini | 72 | 18 | 0.18 | 0.25 (0.16–0.36) | 7.04 | 5,538 |

Missing: 60 records for the 20 clean tasks (not run yet) and 24 for the 8 pending slots. There is
no infrastructure error among the 216 records. Costs are litellm estimates from reported token
counts, not invoices.

Resolved by group:

| Group | Tasks | luna | haiku | mini54 |
|---|---|---|---|---|
| Easy singles | 5 | 5 | 5 | 5 |
| Mid singles | 5 | 4 | 4 | 3 |
| Early development singles | 5 | 5 | 5 | 2 |
| Hard singles | 43 | 33 | 40 | 7 |
| Composites | 14 | 8 | 13 | 1 |
| **All scored** | **72** | **55** | **67** | **18** |
| Without the 8 overlapping singles and the 5 early tasks | 59 | 44 | 54 | 15 |

The last row shows that the overlap and the early tasks do not drive the picture: the rates are
0.75, 0.92 and 0.25 against 0.76, 0.93 and 0.25.

**Is it unsaturated?** Only in part, and it depends on the model.

- The easy tier is saturated (15 of 15) and the early tasks nearly so for the two stronger
  conditions. A fourth condition run only on 20 development tasks (`claude-sonnet-5-5`) resolved
  all 20.
- For Haiku the whole scored set is near the ceiling: 67 of 72, with 40 of 43 hard singles and 13
  of 14 composites. The benchmark is **not unsaturated for the strongest model tested**.
- Round 5 was meant to add difficulty and did not for the stronger conditions: Haiku resolved 23
  of 23 and Luna 20 of 23.
- The set does separate the conditions: of 72 tasks, 16 are resolved by all three, 38 by Luna and
  Haiku only, 12 by Haiku only, 4 by none.
- The 28 remaining tasks are easy or mid tasks. If they behave like the existing easy tier they
  will raise every rate and add little discrimination.

**Why runs fail** (76 failures): 43 `functional_fail`, 14 `fail_and_regression`, 7 `regression`,
11 `empty_patch`, 1 `eval_timeout`. Of the 11 empty patches, 6 hit the 40-call limit and 5 ended
with repeated tool-format errors (4 of them gpt-5.4-mini). No failure is an infrastructure error.
Three examples with evidence:

- `w8667_8674` (8 PRs): Luna and Haiku pass all 12 target tests and both break an existing test —
  a regression, not a missing feature.
- `pr7990`: all three fail the same requirement; the prompt asks for `exp.Create` and the patches
  return another node. This may be a hard task or an under-specified prompt; it was not resolved.
- `pr8972`: no condition resolves it and Luna runs out of steps. The prompt's full decision rule
  has no independent implementation, so task fault is not excluded.

**Strength of the evidence.** On the 72 common tasks Haiku resolves 13 tasks that Luna does not
and Luna 1 that Haiku does not (exact sign test p = 0.002); against gpt-5.4-mini the split is 38 to
1 for Luna and 50 to 1 for Haiku. These are descriptive: one run per task, tasks chosen during
development, eight overlapping pairs, no correction for multiple comparisons. Of 30 task × model
pairs that happen to have two eligible runs, 2 changed between resolved and not resolved, so
single-task differences are within run-to-run noise. The gpt-5.4-mini gap is partly a harness
effect (format errors and step limits), not only code quality.

The composite pass rate is lower than the single-PR rate for Luna and gpt-5.4-mini. A composite
bundles several independent small changes, so a lower rate follows from needing all parts to be
right and does not by itself show harder reasoning.

## 6. Limitations and next steps

- **Incomplete**: 8 of 100 tasks and 84 of 300 records are missing. The set is not frozen.
- **Saturation**: see above; harder single tasks, not more easy ones, are what the set lacks.
- **Selection**: filtered by PR type, size and testability; hard groups added after seeing easy
  results; not a random sample of sqlglot work.
- **Independence**: eight single-PR tasks are sub-requirements of composite tasks.
- **Contamination**: all tasks are public merged PRs from 2026; the model training cut-offs were
  not checked against PR dates and there is no canary.
- **Scoring blind spots**: no equivalent-solution audit; most single-PR prompts quote every hidden
  assertion, so a patch that special-cases the quoted inputs would pass; partial score is coarse;
  the grader self-check has not yet been run on the selected tasks.
- **Validation depth**: 33 tasks have one base-state run instead of two; most tasks were validated
  under an earlier grader version.
- **Prompts**: 69 of 92 were drafted by AI from the PR and its tests; 43 of those were not
  reviewed by a human.
- **Variance and versions**: one run per task; models are addressed by alias and may change;
  the Actions and local runners differ in hardware, so times are not comparable across them.
- **Scaling**: the Actions matrix ran 42–69 task × model jobs in under 30 minutes of wall time. The
  next steps are to finish the 300 records under the frozen manifest, add repeat runs on the tasks
  where models differ, test one alternative correct solution per task, and add hidden variants of
  the prompt examples.

## 7. AI assistance

AI coding assistants (Claude Code and Codex) wrote most of the code, drafted most prompts, ran the
audits and drafted this report; the project owner set the goals, chose the repository, models and
budgets, reviewed results and made the decisions, including which tasks enter the set. No code was
reviewed line by line by a human, and the AI-written failure analyses were not independently
verified. The trajectories of the evaluated models are separate evidence under `runs/` and are not
a record of how the benchmark was built.
