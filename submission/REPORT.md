# A coding-agent benchmark from sqlglot pull requests — report

**Status on 2026-11-16: interim, not final.** The task manifest has 69 complete tasks and 31
pending slots; 129 of the 300 planned task × model records exist. Every number below is generated
from machine-readable results ([results/summary.md](results/summary.md),
[results/per_task.csv](results/per_task.csv)) and will change when the pending work lands. Items
that are not finished are marked *pending*. The acceptance table is in
[ACCEPTANCE.md](ACCEPTANCE.md).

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

| Group | Kind | Selected | Source |
|---|---|---|---|
| Tiered singles | one PR | 15 (5 easy, 5 mid, 5 hard by size of the reference change) | round 3 |
| Hard singles | one PR | 14 + 16 | rounds 4 and 5 |
| Composites | 3–8 consecutive PRs as one task | 14 | round 4 |
| Clean easy/mid | one PR | 10 (6 easy, 4 mid) + 30 *pending* | batch A delivered, no model run yet; rest being built |
| Open slot | — | 1 *pending* | undecided |

The manifest ([tasks/manifest.json](tasks/manifest.json)) is generated from explicit rules
([tasks/selection_rules.json](tasks/selection_rules.json)), not from the directory content. 87
task instances exist; 69 are selected, 13 complete tasks are in reserve and 5 are excluded (three
have no prompt, one composite has a broken reference state, one composite was retired and
replaced). One upstream PR backs at most one selected task: eight complete single-PR tasks are in
reserve because their PR is also a member of a selected composite. A composite counts as one task.

**Development exposure.** The 59 tasks from rounds 3–5 are not held out: all were run by models
before the manifest existed (the 16 round-5 ones in a run still in progress), and the harder groups were added because the first tiered tasks were
close to the ceiling. The five earliest tasks, whose prompts were written with the hidden tests in
view, are kept out of the set. The 10 clean tasks have no recorded model run. [tasks/HISTORY.md](tasks/HISTORY.md) lists every change, including
one corrected and one replaced composite task.

## 4. Scoring and validation

- **Resolved** (primary): every FAIL_TO_PASS test passes, every PASS_TO_PASS test passes, and no
  other test fails or errors (grader 1.4).
- **Score in [0, 1]**: 1 if resolved; otherwise the share of FAIL_TO_PASS tests passing, forced to
  0 on any regression. Empty or non-applying patches, limit stops and grading timeouts score 0.
  The score counts tests, not sub-requirements, and is unevenly weighted: 18 of 43 scored tasks
  have a single FAIL_TO_PASS test, the others 2–13, and one has 85 that move together. It is
  reported separately and should not be read as partial progress.
- **Categories**: `resolved`, `functional_fail`, `regression`, `fail_and_regression`,
  `empty_patch`, `invalid_patch`, `eval_timeout` (model outcomes) and `infra_error`.

Validation actually performed:

| Check | Coverage |
|---|---|
| Base state fails, reference passes, recorded per task | all 69 selected tasks; 37 with 2 base + 2 reference runs, 32 (rounds 3 and 4 singles, three composites) with 1 base + 2 reference runs |
| Grader self-check with wrong variants (regression, missing fix, tampered tests, embedded `conftest.py`, non-applying patch, timeout, …) | 16–17 cases on each of the 5 early tasks (81/81, grader 1.0); 21/21 on one task under grader 1.1; not repeated for the other tasks |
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
| gpt-6-luna | 43 | 29 | 0.29 | 0.67 (0.53–0.80) | 0.87 | 9,345 |
| claude-haiku-5-5 | 43 | 38 | 0.38 | 0.88 (0.76–0.95) | 1.59 | 8,506 |
| gpt-5.4-mini | 43 | 11 | 0.11 | 0.26 (0.15–0.40) | 4.59 | 3,257 |

Missing: 48 records for the 16 round-5 tasks (a run was in progress), 30 for the 10 new clean
tasks and 93 for the 31 pending slots. There is no infrastructure error among the 129 records. Costs are litellm estimates from
reported token counts, not invoices.

Resolved by group (tasks with records only):

| Group | Tasks | luna | haiku | mini54 |
|---|---|---|---|---|
| Tiered singles: easy | 5 | 5 | 5 | 5 |
| Tiered singles: mid | 5 | 4 | 4 | 3 |
| Tiered singles: hard | 5 | 4 | 5 | 1 |
| Hard singles (round 4) | 14 | 8 | 11 | 1 |
| Composites | 14 | 8 | 13 | 1 |

**Is it unsaturated?** Partly, and it depends on the model.

- The easy tier is saturated (15 of 15). On all tiered singles the two stronger conditions resolve
  13 and 14 of 15, and a fourth condition run only there (`claude-sonnet-5-5`) resolved 20 of 20
  development tasks. This group cannot separate strong models.
- For Haiku the whole current set is near the ceiling: 38 of 43, and 13 of 14 composites. The
  benchmark is **not unsaturated for the strongest model tested**.
- The hard singles and composites separate the three conditions: of 28 such tasks, 4 are solved by
  none, 8 by Haiku only, 14 by Luna and Haiku only, 2 by all.
- The 40 clean tasks (10 delivered, 30 pending) are easy or mid tasks. If they behave like the existing easy tier they will
  raise every rate and add little discrimination.

**Why runs fail** (51 failures): 29 `functional_fail`, 9 `fail_and_regression`, 4 `regression`,
8 `empty_patch`, 1 `eval_timeout`. Of the 8 empty patches, 4 hit the 40-call
limit and 4 ended with repeated tool-format errors (3 of them gpt-5.4-mini). No failure is an
infrastructure error. Three examples with evidence:

- `w8667_8674` (8 PRs): Luna and Haiku pass all 12 target tests and both break an existing test —
  a regression, not a missing feature.
- `pr7990`: all three fail the same requirement; the prompt asks for `exp.Create` and the patches
  return another node. This may be a hard task or an under-specified prompt; it was not resolved.
- `pr8972`: no condition resolves it and Luna runs out of steps. The prompt's full decision rule
  has no independent implementation, so task fault is not excluded.

**Strength of the evidence.** On the 43 common tasks Haiku resolves 10 tasks that Luna does not
and Luna 1 that Haiku does not (exact sign test p = 0.012); against gpt-5.4-mini the split is 19 to 1
for Luna and 28 to 1 for Haiku. These are descriptive: one run per task, tasks chosen during development,
no correction for multiple comparisons. Of 30 task × model pairs that happen to have two eligible
runs, 2 changed between resolved and not resolved, so single-task differences are within run-to-run
noise. The gpt-5.4-mini gap is partly a harness effect (format errors and step limits), not only
code quality.

The composite pass rate is lower than the single-PR rate for Luna and gpt-5.4-mini. A composite
bundles several independent small changes, so a lower rate follows from needing all parts to be
right and does not by itself show harder reasoning.

## 6. Limitations and next steps

- **Incomplete**: 31 of 100 tasks and 171 of 300 records are missing. The set is not frozen.
- **Saturation**: see above; harder single tasks, not more easy ones, are what the set lacks.
- **Selection**: filtered by PR type, size and testability; hard groups added after seeing easy
  results; not a random sample of sqlglot work.
- **Contamination**: all tasks are public merged PRs from 2026; the model training cut-offs were
  not checked against PR dates and there is no canary.
- **Scoring blind spots**: no equivalent-solution audit; most single-PR prompts quote every hidden
  assertion, so a patch that special-cases the quoted inputs would pass; partial score is coarse.
- **Prompts**: many were drafted by AI from the PR and its tests; the round-5 prompts were not
  reviewed by a human.
- **Variance and versions**: one run per task; models are addressed by alias and may change;
  the Actions and local runners differ in hardware, so times are not comparable across them.
- **Scaling**: the Actions matrix ran 42–60 task × model jobs in under 30 minutes of wall time. The
  next steps are to finish the 300 records under the frozen manifest, add repeat runs on the tasks
  where models differ, test one alternative correct solution per task, and add hidden variants of
  the prompt examples.

## 7. AI assistance

AI coding assistants (Claude Code and Codex) wrote most of the code, drafted most prompts, ran the
audits and drafted this report; the project owner set the goals, chose the repository, models and
budgets, reviewed results and made the decisions recorded in the chat logs. Details, the list of
what was and was not reviewed by a human, and the raw chat logs are described in
[ai_disclosure/README.md](ai_disclosure/README.md). The trajectories of the evaluated models are
separate evidence under `runs/`.
