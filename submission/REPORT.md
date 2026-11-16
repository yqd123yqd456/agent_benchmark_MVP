# A SQLGlot benchmark for coding agents

**Review draft — 16 November 2026. Selected set: 100 tasks, with 300 model outcomes.**

I built this benchmark around two questions: can an agent reliably handle representative maintenance work, and how does its performance change when a repair requires more complex or multiple changes? The design combines **Normal tasks for behavioral coverage** with **Challenge tasks for probing agent capability**, using the same task interface and automatic evaluator.

Across the selected 100 tasks, Claude Haiku 5.5 resolved **94%**, GPT-6 Luna **81%**, and GPT-5.4-mini **32%**. The results distinguish these model-and-harness configurations, although Haiku remains close to saturation.

## Repository and environment

I chose SQLGlot, a public, MIT-licensed Python SQL parser, transpiler, and optimizer. It had 5,078 merged PRs when checked on 16 November, exceeding the 1,000-PR requirement. Its real parsing, generation, and optimization changes provide observable behavior and existing tests without requiring external services.

Each task uses a Docker image containing the code at a fixed base SHA under `/testbed`. Python 3.12.16 and test dependencies are pinned; a legacy dependency set supports historical commits. The agent sees a one-commit checkout with no upstream history or network access. Hidden tests and reference patches remain outside its container.

I used **mini-swe-agent 2.4.6** with a SQLGlot adapter, shell tools, trajectory logging, and local/Actions orchestration. Single-PR tasks allow 40 steps and 900 seconds; composites allow 150 steps and 2,400 seconds. Commands have a 180-second timeout. Monetary caps vary by model and batch, so this is not an equal-dollar comparison. Submitted patches are replayed and scored in fresh containers.

## Task design

**Normal tasks emphasize representative coverage of routine development.** They are small and medium single-PR changes spanning parsing, SQL generation, dialect conversion, name resolution, type inference, local optimization, and input boundaries. I expanded coverage across behavior types and time periods rather than selecting only tasks that models fail. This is a coverage-oriented sample, not a frequency-weighted estimate of all SQLGlot development.

**Challenge tasks examine agent capability under more demanding requirements.** Hard single-PR tasks involve larger changes or behavior spanning scope, types, optimization, execution, and explicit interfaces. Composite tasks combine three to eight consecutive PRs into one request. They test whether an agent can track multiple requirements, complete the changes, and preserve existing behavior.

| Group | Tasks | Design purpose |
|---|---:|---|
| Normal | 43 | Breadth and reliability on routine repairs |
| Challenge — hard singles | 43 | More involved implementations and interacting behavior |
| Challenge — composites | 14 | Multiple requirements and regression avoidance |
| **Total** | **100** | |

“Hard” originated as a reference-change-size label, not a demonstrated difficulty level. Likewise, combining independent repairs adds workload without necessarily adding reasoning depth. I therefore report these groups separately.

Every task specifies a starting state and prompt, with a reference patch and hidden tests for evaluation. Prompts generally use issue/PR descriptions, but some challenge batches were drafted from commit messages, reference patches, and tests because the upstream descriptions were unavailable. Necessary interface contracts are stated explicitly.

The selected set extends the previous 92 tasks with the **first eight entries in the Clean50 B manifest**, in its existing order. This is a retrospective development-set selection, not a preregistered held-out test. Eight single-PR tasks also occur inside composites; those observations are correlated.

## Scoring and validation

The primary metric is **strict resolution**: all FAIL_TO_PASS target tests and PASS_TO_PASS regression tests must pass, with no additional unexpected test failures. The score in [0,1] is the fraction of target tests passing, forced to zero on regression. Missing or skipped target tests cannot pass. Empty or invalid patches, normal limit exits, and grading timeouts count as failures; infrastructure errors are identified separately.

The evaluator restricts changes to `sqlglot/`, installs hidden tests only after agent execution, and runs the configured regression suite. Three stress tests and the unavailable compiled-extension suite are excluded. Partial scores count tests rather than requirements and can be misleading when a missing module causes an entire test file to fail; strict resolution remains the main result.

Validation includes base failure, clean reference runs, executed prompt examples, and environment isolation checks. A fresh Linux reproduction of one task matched its saved materials and passed 21/21 grader self-checks. Functional audits also rejected incomplete repairs and accepted alternative correct implementations: batch A audited four incomplete and two alternative patches, and batch B audited four of each. These are targeted checks, not proof that every task has exhaustive coverage.

## Results

The three conditions are `openai/gpt-6-luna`, `anthropic/claude-haiku-5-5`, and `openai/gpt-5.4-mini`. The table preserves the report's **earliest eligible available run** rule, excluding aborted rounds but retaining normal failures. The rule was documented retrospectively. Applicable older results were regraded from saved test outcomes under grader 1.4; this is not equivalent to rerunning all patches in containers.

| Group | Tasks | GPT-5.4-mini | Luna | Haiku |
|---|---:|---:|---:|---:|
| Normal | 43 | 24/43 (55.8%) | 40/43 (93.0%) | 41/43 (95.3%) |
| Hard singles | 43 | 7/43 (16.3%) | 33/43 (76.7%) | 40/43 (93.0%) |
| Composites | 14 | 1/14 (7.1%) | 8/14 (57.1%) | 13/14 (92.9%) |
| **Overall** | **100** | **32%** | **81%** | **94%** |

All 300 selected combinations have outcomes, including failures. The eight added B tasks contributed 4/8 for mini and 8/8 each for Luna and Haiku. Estimated API costs attached to the selected records are approximately $8.54, $1.36, and $2.15 respectively; these exclude the full cost of development, repetitions, checks, and compute.

Mini and Luna resolve fewer Challenge tasks than Normal tasks, consistent with the intended capability probe. Haiku stays around 93–95% across groups, so the benchmark is only partly unsaturated. Failures include incorrect transformations, regressions, tool-format errors, and limit exits: the score measures end-to-end agent performance, not coding knowledge alone.

Repeated runs sometimes change outcomes. On fifteen repeated batch-A tasks, four model/task outcomes changed in either direction. Later successes do not replace earlier eligible failures. Sonnet's separate 20-task development run is excluded from this three-model comparison.

## Limitations and next steps

The main limitations are adaptive task selection, overlapping PRs, uneven hidden-test coverage, reference-derived specifications, possible rejection of semantically valid alternative outputs, and potential prior exposure to public patches. Network isolation prevents direct retrieval during a run but does not rule out training contamination. Historical budgets and execution resources also limit cost and speed comparisons.

My next priorities are to strengthen boundary tests, review ambiguous specifications, audit more alternative solutions, and calibrate a stronger model on a fixed stratified subset. Repeated runs should measure variability without selecting the best outcome. Scaling can reuse immutable images, checkpoint each task/model pair, and recover grading from saved patches instead of repeating model calls.

The 100-task results are assembled for this review; final packaging must still synchronize the selected manifest, run records, and artifacts. The wider batch-B Actions workflow need not finish for these eight completed tasks to be reported.

## AI assistance and reproducibility

Claude Code assisted with research, implementation, prompt drafting, experiments, audits, and reporting. I directed the design, scope, budgets, and review. AI-generated materials have not all received independent human review.

The submission includes Docker definitions, pinned dependencies, task materials, generation/grading/benchmark scripts, configurations, and raw results. Linux or WSL2 is the supported build path. Development chat logs are separate from evaluated-agent trajectories; some cloud/web conversation exports and the final upload still need completion.
