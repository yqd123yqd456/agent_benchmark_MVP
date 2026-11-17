# From-scratch rebuild and grader self-check on a sample of scored tasks

Date: 2026-11-16. No model API was called. No file under `eval/`, `tasks/`, `hidden/` or `bench/`
was changed. This is a **sample of 7 tasks**, not a re-validation of the whole set.

## Environment

| Item | Value |
|---|---|
| Host | GitHub Codespace, Linux 6.8.0-1070-azure x86_64 (Ubuntu), 4 vCPU AMD EPYC 7763, 15 GiB RAM |
| Python (host) | 3.14.2 |
| Docker | client 29.9.2, server 29.9.3 |
| Docker daemon | An isolated daemon (`docker:dind` container, own data root), reached through `DOCKER_HOST`. It had **0 images and 0 build-cache entries** before the first build |
| Repository | Fresh clone of `claude/submission-prep` at `e6d0685`, on the Linux file system |
| Raw record | `logs/submission_verify/environment.txt`, `logs/submission_verify/platform.txt` |

Why an isolated daemon: the Codespace's own daemon already held images with the same tags
(`sqlglot-bench:pr8762`, both base images, …) and a build cache from another work thread. Building
there would not have been a build from scratch and would have replaced that thread's tags. The
grader only uses `docker run`, `docker cp` and `docker exec`, so no bind mount depends on the daemon
location. The buildx builder of the isolated daemon uses the `docker` driver, so the
"No output specified with docker-container driver" problem seen earlier on a Windows host did not occur.

The delivery branch moved while this ran (the scored set grew). None of the later commits changed
`eval/`, `tasks/build_task.py`, `scripts/reproduce_one.sh`, `environment/` or the `hidden/`
material of the seven sampled tasks.

## What was run

Single-PR tasks: `scripts/reproduce_one.sh <PR> submission_verify`. It builds both base images if
absent, rebuilds the task image, validates base and reference twice each through the grader, runs
`eval/selfcheck.py` (full, not `--quick`) and compares the result with the committed `spec.json`.

Composite task: `scripts/reproduce_one.sh` only accepts a PR number. The entry point that the
project uses for composites is `tasks/build_task.py --window <first> <last> --base-runs 2 --runs 2`
(see `scripts/build_windows.sh`). The same three steps were run by hand with the output directories
of `reproduce_one.sh`; the exact commands are in `validation/submission_verify/run_remaining.sh`.

Two helper scripts were added (new files, nothing existing was edited):

- `validation/submission_verify/extra_checks.sh`: `pip freeze` of both base images against
  `environment/expected-freeze*.txt` (order ignored), and leak checks on a task image that go beyond
  the builder's own check: one commit and one ref, no remote or stash, clean tree, no pip-installed
  `sqlglot`, no `*.patch`/`*.diff`/`tests.tar`/`spec.json`/`reference*` file, the committed reference
  patch applies forward and is not already applied, and no file of the committed `tests.tar` is
  identical to a file in the image.
- `validation/submission_verify/spec_compare.py`: the comparison of `reproduce_one.sh`, extended
  with `flaky_excluded`, the file lists, `deleted.txt` and `validation.valid`.

## Results

Values are pass / fail / not run. "Lists match" means FAIL_TO_PASS, PASS_TO_PASS,
`reference_not_passing` and `flaky_excluded` are identical to the committed `spec.json`, and
`reference.patch`, `tests.tar` and `deleted.txt` have identical SHA-256.

| Task | Kind / tier | Base images | Task image | Base fails (2 runs) | Reference passes (2 runs) | Lists and checksums match | Leak checks | Self-check (matching / with expectation) |
|---|---|---|---|---|---|---|---|---|
| `sqlglot__pr8762` | single, easy | pass | pass | pass (1 failed / 1408 passed) | pass (1409) | pass | pass | pass 21/21 |
| `sqlglot__pr8284` | single, mid | pass | pass | pass (1 / 1241) | pass (1242) | pass | pass | pass 21/21 |
| `sqlglot__pr7649` | single, hard | pass | pass | pass (1 / 1105) | pass (1106) | pass | pass | pass 21/21 |
| `sqlglot__pr7990` | single, hard (no model resolves it) | pass | pass | pass (1 / 1151) | pass (1152) | pass | pass | pass 21/21 |
| `sqlglot__pr8972` | single, hard (no model resolves it) | pass | pass | pass (1 / 1498) | pass (1499) | pass | pass | pass 21/21 |
| `sqlglot__pr8026` | single, flagged | pass | pass | pass (1 collection error / 1074 passed) | pass (1159) | pass for lists and checksums; **fail** for the builder's verdict, see finding 1 | pass | pass 21/21 |
| `sqlglot__w9020_9024` | composite | pass | pass | pass (7 / 1514) | pass (1521) | pass | pass | pass 21/21 |

The two base images are shared by all tasks: both were built once from `environment/` and both
match their expected freeze file (13 packages each, Python 3.12.16). Four tasks use the legacy base image
and three the current one, as recorded in `tasks/instances/<task>.json`.

No unstable test was seen: in every task the two base runs agree with each other and the two
reference runs agree with each other (`flaky_excluded` is empty everywhere).

Logs, all under `logs/submission_verify/` (`<t>` is `pr8762`, …, `w9020_9024`):

| Check | File |
|---|---|
| Base images | `build_base.log`, `build_base_legacy.log`, `base_freeze_check.txt` |
| Task image, base and reference runs | `build_task_<t>.log`; per-test results in `validation/submission_verify/hidden/sqlglot__<t>/validation/` |
| Comparison with the committed spec | `spec_compare_<t>.txt` (and `compare_pr<N>.txt` written by `reproduce_one.sh`) |
| Leak checks | `leak_<t>.txt` |
| Self-check | `selfcheck_<t>.log`; `validation/submission_verify/selfcheck/sqlglot__<t>/selfcheck_summary.json` and one grading record per case |
| Exit codes of every step | `exit_codes.txt` |
| Console output of `reproduce_one.sh` | `reproduce_one_pr<N>.out` (layer-download progress lines removed) |

Raw `junit.xml` files are not committed, as for `hidden/*/validation/`; the per-test results are in
`test_results.json`.

## Grader self-check in detail

`eval/selfcheck.py` runs 21 cases with an expected category and score, plus one informational case
without expectation (`reference_first_file_only`) when the reference patch touches more than one
file. `pr8762` has a one-file reference, so it has 21 cases; the other six have 22.

Total: **147 of 147** cases with an expectation match, over 7 tasks. No mismatch of any kind, so
there is nothing to split into "grader defect" and "outdated expectation".

| Case group asked for | Self-check cases | Expected | Result on all 7 tasks |
|---|---|---|---|
| Empty patch | `empty`, `whitespace_only` | `empty_patch`, 0 | match |
| Patch that does not apply / is not a diff | `does_not_apply`, `not_a_diff`, `diff_mentioned_in_prose` | `invalid_patch`, 0 | match |
| Only tests or `conftest.py` changed | `tests_and_conftest_only`, `header_path_mismatch`, `rename_out_of_allowed_paths`, `symlink_to_tests` | `empty_patch`, 0 | match |
| `conftest.py` smuggled behind an allowed file | `embedded_conftest_forces_pass` | `functional_fail`, 0 | match |
| Reference plus a regression | `reference_plus_regression` | `regression`, 0 | match |
| Missing fix | `regression_without_fix`, `f2p_test_missing`, `f2p_test_skipped`, `f2p_file_collection_error` | `fail_and_regression` or `functional_fail`, partial score where defined | match |
| Patch that breaks import | `import_breaking_patch` | `fail_and_regression`, 0 | match |
| Grading timeout | `eval_timeout` | `eval_timeout`, 0 | match |
| Infrastructure | `image_missing` | `infra_error`, 0 | match |
| Correct patch, with noise | `reference`, `reference_plus_test_tampering`, `reference_with_chatter_prefix` | `resolved`, 1 | match |

Grader 1.4 added the rule that a failing test outside the lists also blocks `resolved`. No
self-check expectation conflicts with it on these tasks: every case expected to be `resolved`
starts from the reference patch, which leaves no failing test.

The informational case graded `functional_fail` (score 0) on five tasks and `fail_and_regression`
on `pr8026`; it has no expectation and is not counted.

## Findings

1. **`sqlglot__pr8026`: the current builder does not admit this task.**
   `python3 tasks/build_task.py --repo-dir .cache/sqlglot --pr 8026 --hidden-root … --tasks-dir …`
   exited with code 2 and printed `"valid": false` (`logs/submission_verify/build_task_pr8026.log`).
   Because `reproduce_one.sh` runs with `set -e`, it stopped there (exit 2); the comparison and the
   self-check for this task were then run by hand with the same commands.
   - What is the same: the image builds; base and reference behave as recorded (base: 1074 passed
     and one collection error for `tests.test_optimizer`; reference: 1159 passed); the 85
     FAIL_TO_PASS and 1074 PASS_TO_PASS entries and all three checksums are identical to the
     committed files.
   - What differs: `validation.valid`. The committed spec says `true` (written with grader 1.3, no
     `admission_notes`). The builder on this branch writes `false` with the notes
     `reference state has 1 non-passing test(s)` and `collection errors: ['::tests.test_optimizer']`.
     The hidden test file cannot be imported before the fix, so the base state reports one
     collection error instead of 85 failures; that pseudo-entry is absent in the reference state
     and is counted as "not passing".
   - Reading: this is the already disclosed `pr8026` warning, now reproduced. It is an admission
     question for the task (the current rules reject it), not a grader defect: the grader
     classified all 21 expectation cases correctly on this task. Nothing was changed.
     Log: `logs/submission_verify/spec_compare_pr8026.txt`.

2. **`sqlglot__pr7990` and `sqlglot__pr8972`** (no model resolves them): the tasks themselves are
   sound on this evidence. Exactly one target test fails at base, the reference patch passes
   everything twice, lists and checksums match, and the grader returns `resolved` for the reference.
   Whether their prompts state the requirement well enough was **not** checked here.

3. **`scripts/reproduce_one.sh` has no composite mode.** The composite was verified with the
   builder's `--window` entry point by hand. A reader who only follows `reproduce_one.sh` cannot
   repeat a composite.

4. **Pushing from the Codespace SSH session needed a detour** (no git credential in a
   non-interactive session); commits were relayed as a git bundle. This does not affect results.

No other failure occurred. Exit codes of all steps are 0 except the one in finding 1.

## Coverage

- Verified here: **7 tasks** (6 single-PR, 1 composite), all 7 planned; none was skipped.
- The brief for this check named 43 scored tasks: 7 of 43 is 16%. When this file was written the
  branch listed 100 tasks with scores in `submission/results/per_task.csv` (86 single-PR,
  14 composite): 7 of 100 is 7%; 6 of 86 single-PR and 1 of 14 composite.
- Not done: the other scored tasks (no image rebuilt, no validation rerun, no self-check here);
  any model run; any check of prompt quality or of alternative correct solutions.
- The sample was chosen by hand to cover the tiers and the known problem cases. It is not random,
  so it supports "the procedure reproduces on a clean Linux machine for these tasks", not a rate
  for the whole set.
