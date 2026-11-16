# Submission guide

A coding-agent benchmark built from merged pull requests of
[tobymao/sqlglot](https://github.com/tobymao/sqlglot), run with mini-swe-agent and graded
automatically in Docker.

**Status on 2026-11-16: interim.** 69 of 100 tasks are complete and 129 of 300 task × model
records exist. See [ACCEPTANCE.md](ACCEPTANCE.md) for what is verified and what is missing, and
[REPORT.md](REPORT.md) for the written report.

## What is where

The benchmark code keeps the layout of the repository so that every script runs unchanged. The
`submission/` folder adds the final manifest, the result tables and the documents.

| Path | Content |
|---|---|
| `submission/REPORT.md` | Short report: environment, tasks, scoring, results, limits, AI use |
| `submission/PROCEDURE.md` | The four stages step by step: script, command, recorded result; placeholders for what waits on the final task list |
| `submission/ACCEPTANCE.md` | Requirement-by-requirement status and the list of open items |
| `submission/tasks/manifest.json` (`manifest.md`) | The 100 task slots: source PRs, base commit, versions, prompt, environment, evaluator material with checksums, validation evidence, development exposure, selection reason |
| `submission/tasks/selection_rules.json`, `HISTORY.md` | Selection rules and the history of the task set |
| `submission/configs/final_protocol.json` | The three model conditions, limits, record-selection rule, denominators |
| `submission/results/all_records.csv` | Every recorded agent run (all models, all rounds, all attempts) |
| `submission/results/per_task.csv` | One row per task slot × condition (100 × 3) |
| `submission/results/summary.json` (`summary.md`) | Coverage, strict resolved rate, groups, repeats, paired comparisons |
| `submission/results/evidence_manifest.json` | Provenance and checksums of the evidence behind each record; GitHub Actions artifact list |
| `submission/REGRADE.md` | How old patches are re-graded with the final grader |
| `submission/ai_disclosure/` | AI use and where the development chat logs are |
| `environment/` | `Dockerfile.base`, `Dockerfile.task`, pinned requirements and expected `pip freeze` |
| `tasks/` | Task generation: candidate listing, task build and validation, prompts, instances, selection notes |
| `hidden/<task>/` | Evaluator material: hidden tests, reference patch, test lists, validation runs. **Never copied or mounted into the agent container** |
| `eval/` | Grader (`evaluate.py`), container script, grader self-check and unit tests |
| `bench/` | mini-swe-agent configuration, round runner, monitor |
| `scripts/`, `.github/workflows/` | Image builds, round launchers, GitHub Actions matrix and aggregation |
| `runs/`, `results/`, `logs/`, `validation/` | Raw evidence (trajectories, patches, per-test results, logs). In the evidence archive |

## Requirements

Linux x86_64 with Docker, Python ≥ 3.10 and git; about 6 GB of disk for images. On Windows use
WSL2 with the repository cloned inside the WSL file system (task builds fail under native Windows
Python, see [SMOKE.md](SMOKE.md)). No GPU. A model API key is needed only to run a model.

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

`build_manifest.py` exits with code 1 while task slots are pending. `check_submission.py --strict`
fails until all 100 tasks and 300 records are present.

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

## Adding the pending tasks

1. Commit the task material in the usual layout (`tasks/instances/<id>.json`,
   `tasks/prompts/<id>.md`, `hidden/<id>/`).
2. Add the ids to a group in `submission/tasks/selection_rules.json` and lower the matching
   `pending_slots` count.
3. Run the three models under the limits in `submission/configs/final_protocol.json`.
4. Rerun the five commands above; set `"status": "frozen"` in both JSON files when the manifest
   reports 100 complete tasks.

## Archives

`python submission/scripts/build_package.py` writes three archives under `dist/` with a
`FILES.sha256` inside each and `dist/PACKAGES.json` with sizes and checksums:

| Archive | Content |
|---|---|
| `sqlglot_bench_main.zip` | Code, environments, task material, manifest, tables, report |
| `sqlglot_bench_evidence.zip` | Trajectories, patches, per-test results, logs, validation runs |
| `sqlglot_bench_ai_chat_logs.zip` | Development chat logs (`submission/scripts/export_chat_logs.py`) |

Sizes on 2026-11-16: main 5.1 MB, evidence 55.4 MB, chat logs 22.1 MB. The main archive fits the
10 MB limit; the other two are shared through a Google Drive link.

Drive link: **not uploaded yet** (to be added by the project owner).
