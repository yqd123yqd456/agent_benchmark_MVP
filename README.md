# sqlglot coding-agent benchmark (work in progress)

A benchmark of real bug-fix tasks mined from merged pull requests of
[tobymao/sqlglot](https://github.com/tobymao/sqlglot), run with
[mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) and graded automatically in Docker.

**Current overview (2026-11-20, Chinese):** [`docs/discussion/`](docs/discussion/README.md) holds a
one-page project overview (task definition, run pipeline, results of all rounds so far), a walk-through
of the run infrastructure with its known gaps, a list of open questions, and likely interview questions.
The status paragraph below describes the first validation stage only.

**Status (2026-11-15):** small-scale validation only. Five development tasks are built and
validated; the grader self-check passes. A real two-task Luna/Haiku pilot completed four
resolved runs; this is not a formal benchmark result. See
[`docs/round2_codespace_validation.md`](docs/round2_codespace_validation.md).
Runtime v2 adds command cleanup, phase timing and bounded asynchronous grading;
see [`docs/runtime_v2.md`](docs/runtime_v2.md) for checks and the next paired run.

## How a task works

| Item | Definition |
|---|---|
| Start state | Source snapshot of the PR's parent commit in `/testbed`, re-initialised as a one-commit git repo |
| Prompt | Hand-written issue-style statement in `tasks/prompts/<id>.md` (behaviour and examples, no file names) |
| Agent environment | Task image, `--network none`, 2 CPUs / 4 GB; no upstream history, no PyPI copy of sqlglot |
| Hidden material | Post-fix test files and the reference patch under `hidden/<id>/`; never copied into the agent image |
| Grading | New container from the task image; model patch restricted to `sqlglot/**` (patch text filter, `git apply --include`, and a restore of everything else after applying); hidden tests overwrite `tests/`; full test suite |
| Score | `resolved` (all FAIL_TO_PASS and all PASS_TO_PASS tests pass) and a partial `score` in [0, 1] |

## Layout

```
environment/   Dockerfile.base, Dockerfile.task, pinned requirements (current + legacy)
tasks/         list_candidates.py, build_task.py, make_dataset.py, prompts/, instances/
hidden/        per task: tests.tar, reference.patch, spec.json (FAIL_TO_PASS / PASS_TO_PASS), validation/
eval/          evaluate.py (grader), container_eval.sh, selfcheck.py
bench/         configs/ (agent config, scripted test agents), run_condition.sh, score_run.py
dataset/       agent-facing JSONL (instance_id, problem_statement, image_name)
runs/          raw mini-swe-agent output (trajectories, preds.json)
results/       graded output (score.json per instance, results.jsonl, summary.json)
validation/    self-check outputs and cross-platform comparisons
logs/          raw build and run logs per platform
research/      planning research record (input, tool usage, findings)
```

## Requirements

Linux x86_64 with Docker (on Windows: WSL2 + Docker Desktop, with the repository cloned inside
the WSL file system), Python >= 3.10, git. About 6 GB of disk for images.

```bash
python3 -m venv .venv && . .venv/bin/activate
```
```bash
pip install -r requirements-host.txt
```

## Reproduce the validation of one task

Builds both base images if missing, rebuilds the task, re-validates it (base fails / reference
passes, twice each), runs the 21-case grader self-check and compares with the committed files.
Takes about 15 minutes on 4 cores. No API key needed.

```bash
scripts/reproduce_one.sh 9088 local
```

## Individual steps

```bash
scripts/build_base.sh
```
```bash
scripts/build_base.sh legacy
```
```bash
git clone https://github.com/tobymao/sqlglot .cache/sqlglot
```
```bash
python3 tasks/build_task.py --repo-dir .cache/sqlglot --pr 9088
```
```bash
python3 eval/evaluate.py --instance-id sqlglot__pr9088 --reference --out-dir results/manual/ref
```
```bash
python3 eval/selfcheck.py --instance-id sqlglot__pr9088 --out-dir validation/local/selfcheck
```

## Run an agent

Pipeline test without any API call (scripted agent, not a model):

```bash
bench/run_condition.sh scripted_fix_pr9088 scripted smoke 1 bench/configs/scripted_fix_pr9088.yaml
```

One task with a real model (set the provider key in the environment first; never commit it):

```bash
export ANTHROPIC_API_KEY=...   # typed in your shell only
```
```bash
bench/run_condition.sh pilot1_haiku anthropic/claude-haiku-5-5 smoke 1
```

`run_condition.sh` sets `MSWEA_GLOBAL_COST_LIMIT=5` (USD) unless you override it. Limits per task
are in `bench/configs/sqlglot.yaml`: 60 model calls, 1 USD, 1500 s wall time, 180 s per command.

## Result categories

`resolved`, `functional_fail`, `regression`, `fail_and_regression`, `empty_patch`,
`invalid_patch`, `eval_timeout` are model outcomes. `infra_error` (API/auth/rate-limit errors,
container or grader failures) and `not_run` are infrastructure outcomes; they are retried and
always reported separately.
