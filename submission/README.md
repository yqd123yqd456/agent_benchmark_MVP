# Submission guide

A coding-agent benchmark built from merged pull requests of
[tobymao/sqlglot](https://github.com/tobymao/sqlglot), run with mini-swe-agent and graded
automatically in Docker.

**Status on 2026-11-16:** 100 tasks, 300 of 300 task × model records. See [REPORT.md](REPORT.md) for the written report.

## What is where

The benchmark code keeps the layout of the repository so that every script runs unchanged. The
`submission/` folder adds the final manifest, the result tables and the documents.

| Path | Content |
|---|---|
| `submission/REPORT.md` | Short report: environment, tasks, scoring, results, limits, AI use |
| `submission/PROCEDURE.md` | The four stages step by step: script, command, recorded result; placeholders for what waits on the final task list |
| `submission/tasks/manifest.json` (`manifest.md`) | The 100 task slots: source PRs, base commit, versions, prompt, environment, evaluator material with checksums, validation evidence, development exposure, selection reason |
| `submission/tasks/selection_rules.json` | Selection rules and the history of the task set |
| `submission/configs/final_protocol.json` | The three model conditions, limits, record-selection rule, denominators |
| `submission/results/all_records.csv` | Every recorded agent run (all models, all rounds, all attempts) |
| `submission/results/per_task.csv` | One row per task slot × condition (100 × 3) |
| `submission/results/summary.json` (`summary.md`) | Coverage, strict resolved rate, groups, repeats, paired comparisons |
| `submission/ai_disclosure/chat_logs/` | Development conversation log |
| `environment/` | `Dockerfile.base`, `Dockerfile.task`, pinned requirements and expected `pip freeze` |
| `tasks/` | Task generation: candidate listing, task build and validation, prompts, instances, selection notes |
| `hidden/<task>/` | Evaluator material: hidden tests, reference patch, test lists, validation runs. **Never copied or mounted into the agent container** |
| `eval/` | Grader (`evaluate.py`), container script, grader self-check and unit tests |
| `bench/` | mini-swe-agent configuration, round runner, monitor |
| `scripts/`, `.github/workflows/` | Image builds, round launchers, GitHub Actions matrix and aggregation |
| `submission/results/all_records.csv` | Every recorded run; raw trajectories and logs are in the separate evidence archive |

## Requirements

Linux x86_64 with Docker, Python ≥ 3.10 and git; about 6 GB of disk for images. On Windows use
WSL2 with the repository cloned inside the WSL file system (task builds fail under native Windows
Python). No GPU. A model API key is needed only to run a model.

```bash
python3 -m venv .venv && . .venv/bin/activate
```
```bash
pip install -r requirements-host.lock.txt
```

## Reproduce without any API key

Rebuild the tables from the committed raw results (no Docker):

```bash
python submission/scripts/collect_records.py
```
```bash
python submission/scripts/build_manifest.py
```
```bash
python submission/scripts/summarize_results.py
```
```bash
python submission/scripts/evidence_manifest.py
```
```bash
python submission/scripts/check_submission.py
```


Rebuild one environment, validate the task (base fails, reference passes, twice each) and run the
grader self-check (Docker, about 15 minutes):

```bash
scripts/reproduce_one.sh 9088 local
```

If `docker build` prints "No output specified with docker-container driver", select a builder that
loads images into Docker first, for example `export BUILDX_BUILDER=default`.

Grade a patch, the reference patch, or an empty patch for one task:

```bash
python3 eval/evaluate.py --instance-id sqlglot__pr9088 --reference --out-dir results/manual/ref
```

## Run a model

```bash
export ANTHROPIC_API_KEY=...   # in your shell only; never commit it
```
```bash
bench/run_condition.sh pilot1_haiku anthropic/claude-haiku-5-5 smoke 1
```

Full rounds use `bench/round.py` (local) or the `bench-matrix` workflow with a manifest from
`tasks/rounds/*_actions.json` (GitHub Actions; keys are repository secrets). After a round, rerun
the five commands above to update the tables.
