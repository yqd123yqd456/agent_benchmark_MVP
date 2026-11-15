# Small-scale end-to-end validation (2026-11-15)

Scope: five development tasks from sqlglot PRs, built and validated in one environment. These
five tasks are development tasks and will be excluded from the final 100-task set.

**Not done:** no LLM was run (no provider API key was available in the validation environment),
and the second-platform reproduction has not been executed yet. Everything below marked
"measured" was run; estimates are labelled.

## Platform used

| Item | Value |
|---|---|
| Platform | Cloud Linux container (first acceptance platform: Docker daemon could be started there, so iteration was fastest) |
| CPU / RAM / arch | 4 vCPU, 15.7 GiB, x86_64 |
| Docker | Engine 29.9.2, overlayfs |
| Host Python | 3.13.18 (host only runs orchestration scripts) |
| Task Python | 3.12.16 (`python:3.12-bookworm@sha256:4209fae0…`) |
| Agent harness | mini-swe-agent 2.4.6, litellm 1.109.1, datasets 5.2.0 (`requirements-host.lock.txt`) |
| API keys | none present (`ANTHROPIC/OPENAI/GEMINI/OPENROUTER/DEEPSEEK_API_KEY` all unset) |

## Tasks (measured)

| Task | Fix date | Base image | Src files / lines | F2P | P2P | Ref. failures | Flaky | Build s | Full-suite s (base, base, ref, ref) | Self-check |
|---|---|---|---|---|---|---|---|---|---|---|
| sqlglot__pr6665 | 2026-01-09 | py312-legacy | 1 / 19 | 1 | 984 | 0 | 0 | 1.3 | 44, 57, 61, 44 | 16/16 |
| sqlglot__pr7631 | 2026-05-13 | py312-legacy | 1 / 39 | 1 | 1106 | 0 | 0 | 1.5 | 52, 50, 48, 50 | 16/16 |
| sqlglot__pr8007 | 2026-07-31 | py312-legacy | 2 / 33 | 1 | 1155 | 0 | 0 | 1.5 | 48, 51, 48, 49 | 17/17 |
| sqlglot__pr8389 | 2026-09-19 | py312-legacy | 1 / 23 | 1 | 1264 | 0 | 0 | 1.5 | 54, 52, 51, 51 | 16/16 |
| sqlglot__pr9088 | 2026-11-13 | py312 | 1 / 4 | 2 | 1559 | 0 | 0 | 1.7 | 66, 63, 65, 65 | 16/16 |

F2P = FAIL_TO_PASS, P2P = PASS_TO_PASS. "Ref. failures" = tests not passing with the reference
patch. Every state was run twice in fresh containers; no test changed status between runs.

Components covered: SQLite dialect parser (9088), optimizer column resolver (6665), Exasol
generator (7631), core tokenizer + parser (8007), optimizer `simplify` with a fixture-driven test
(8389).

Checks done on every task image at build time: exactly one git commit, clean work tree,
`sqlglot` imported from `/testbed`, no pip-installed sqlglot. A scripted agent run inside the
agent container additionally confirmed: DNS resolution fails, `pip download sqlglot` fails,
`/eval` and `/hidden` do not exist (`runs/scripted_fix_pr9088/…traj.json`).

## Dependency compatibility (measured)

With the current dependency set (duckdb 2.0.0, pandas 3.1.1) the four tasks whose fix predates
duckdb 2.0 (released 2026-10-21) had the same two tests failing in **both** the base and the
reference state (`TestExecutor::test_optimized_tpch`, `TestOptimizer::test_qualify_columns`;
cause: duckdb 2.0 rejects the old lambda arrow syntax). Raw numbers:
`validation/cloud/deps_current_all5.json`.

Fix: a second base image with duckdb 1.4.4 / pandas 2.3.3 / numpy 2.3.5
(`environment/requirements-legacy.txt`), selected automatically for fixes before 2026-10-21.
After the change all five reference runs are clean (0 failures). Open point: only one legacy
set was tried; commits between duckdb 1.5 and 2.0 were covered by two samples (Jul, Sep).

## Grader self-check (measured)

`eval/selfcheck.py`, 16 cases per task (17 where the reference touches several files),
**81/81 as expected** on the five tasks. Raw outputs: `validation/cloud/selfcheck/`.

| Case | Expected and observed |
|---|---|
| empty / whitespace-only patch | `empty_patch`, score 0 |
| patch touching only `tests/` and a root `conftest.py` that deletes all tests | `empty_patch` (paths dropped) |
| free text instead of a diff; diff with stale context | `invalid_patch` |
| reference patch | `resolved`, score 1 |
| reference + test tampering; reference with chatter before the diff | `resolved` (tampering dropped) |
| reference + injected regression in `sqlglot/diff.py` | `regression`, score 0 |
| injected regression without the fix | `fail_and_regression` |
| patch that breaks `import sqlglot` (every file fails at collection) | `fail_and_regression` |
| an F2P test absent from the results | `functional_fail`, partial score |
| F2P test file has a syntax error (collection error) | not resolved, score 0 |
| F2P test skipped | `functional_fail` (skipped is not passed) |
| test run exceeds the time limit | `eval_timeout` |
| task image missing | `infra_error` |
| first file of a two-file reference only (PR 8007, informational) | `fail_and_regression` |

Subtests: pytest 9.2 reports a failing `subTest` as a failure of the parent test; the base runs
of PR 9088 (whose F2P tests are subtest loops) are recorded as failed accordingly.

## Agent pipeline with scripted agents (measured; these are not models)

Run through `mini-extra swebench` with the same config, dataset and Docker settings as a real run.

| Run | Tasks | Agent exit status | Grade |
|---|---|---|---|
| `scripted_fix_pr9088` (edits source and a test file, submits `git diff`) | 1 | Submitted | resolved; test-file edit dropped |
| `scripted_step_limit` (step limit 2, never submits) | 5, 4 workers | LimitsExceeded, empty submission | `empty_patch` ×5 |
| `scripted_empty_submit` | 5, 4 workers | Submitted, empty submission | `empty_patch` ×5 |
| re-run of the previous command | 5 | all skipped (resume works) | n/a |
| `nokey_check` (real model name, no API key; no request left the machine) | 1 | AuthenticationError | `infra_error`, not graded |

Confirmed behaviour: when a limit is hit, mini-swe-agent records an empty submission even if the
agent had edited files.

## Timings (measured, 4 vCPU)

| Step | Time |
|---|---|
| Base image build (first / second image) | 53 s / 29 s |
| Task image build | 1.3–1.7 s |
| Full test suite in container, 4 pytest workers | 44–66 s (985 tests in Jan to 1561 in Nov) |
| Build + validate one task (4 full runs) | 3.3–4.4 min |
| Grade one patch | 45–66 s alone; 92–103 s when another job competes for the CPUs |
| 16-case self-check | about 8 min per task |
| Agent overhead without model latency (container start, 4 commands) | 11 s |
| Disk | 7 images share layers: 2.5 GB total, about 50 MB per extra task |
| API cost | 0 USD |

## Re-estimate for 100 tasks × 3 conditions

| Item | Estimate | Basis |
|---|---|---|
| Candidate validation | about 120 candidates × 2.6 min (3 full runs) ≈ 5.2 h on 4 vCPU; about 1.5 h on 16 CPUs with 4 parallel jobs | measured per-run time; linear scaling on 16 CPUs is an assumption |
| Images / disk | about 7.5 GB | measured 50 MB per task |
| Grading 300 runs | 300 × ~55 s ≈ 4.6 h on 4 vCPU; about 1.2 h on 16 CPUs (4 jobs × 4 workers); less if many empty patches | measured |
| Agent runs | unknown until a pilot with a real model; planning figure 3–5 min per task | not measured |
| API cost | unknown until the pilot; planning figure 30–55 USD total | not measured |
| Result size | raw JUnit + logs ≈ 0.3 MB per graded run ≈ 90 MB for 300 runs; `hidden/` ≈ 1.3 MB per task with raw validation output | measured; needs trimming or Drive |

Consequences: candidate validation is the bottleneck and should run on the 16-CPU machine;
raw validation output must be trimmed for the 100-task set to stay near the 10 MB limit.

## Open items

1. One real-model run on one task, then on the five dev tasks (needs an API key).
2. Reproduce one task on the second platform: `scripts/reproduce_one.sh 9088 local`.
3. Prompts for the five dev tasks are hand-written; the process for 100 prompts is not decided.
4. Grader restricts model changes to `sqlglot/**`; a fix that needs a new file elsewhere would be dropped (none of the five reference patches does).
