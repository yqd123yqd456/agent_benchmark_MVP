# SQLGlot coding-agent benchmark

A benchmark for coding agents built from 100 real, merged pull requests of
[tobymao/sqlglot](https://github.com/tobymao/sqlglot). Each task gives an agent a repository
snapshot and an issue-style request; a hidden test suite decides whether the change is correct and
breaks nothing else. Agents run with [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent)
in network-isolated Docker containers, locally or as a sharded GitHub Actions matrix.

## Results

One run per task and model, strict resolution (all target tests pass, no regression), grader 1.4.

| Group | Tasks | gpt-5.4-mini | gpt-6-luna | claude-haiku-5-5 |
|---|---:|---:|---:|---:|
| Normal (easy and mid single-PR changes) | 43 | 55.8% | 93.0% | 95.3% |
| Hard single-PR changes | 43 | 16.3% | 76.7% | 93.0% |
| Composites (3–8 consecutive PRs in one request) | 14 | 7.1% | 57.1% | 92.9% |
| **All** | **100** | **32%** | **81%** | **94%** |

All 300 task × model outcomes are recorded, with no infrastructure error. The set separates the
three configurations but is close to saturated for the strongest one; see
[the report](submission/REPORT.md) for the analysis and
[known gaps](REMAINING.md) for what is not done.

Per-task results: [`submission/results/per_task.csv`](submission/results/per_task.csv). Tables:
[`submission/results/summary.md`](submission/results/summary.md). Task list:
[`submission/tasks/manifest.md`](submission/tasks/manifest.md).

## How a task works

| Item | Definition |
|---|---|
| Start state | Source snapshot of the PR's parent commit in `/testbed`, re-initialised as a one-commit git repository |
| Prompt | Issue-style statement in `tasks/prompts/<id>.md`: behaviour and examples, no file names |
| Agent environment | Task image, no network, 1 CPU / 3 GB; no upstream history and no PyPI copy of sqlglot |
| Hidden material | Post-change test files and the reference patch under `hidden/<id>/`; never copied into the agent's container |
| Grading | Fresh container; the patch is limited to `sqlglot/`; hidden tests replace `tests/`; full suite |
| Outcome | `resolved` if every FAIL_TO_PASS and PASS_TO_PASS test passes and nothing else fails; a partial score in [0, 1] is reported separately |

## What makes the grading trustworthy

- **Grader self-check.** Every task can be checked with 21 patches of known outcome (empty patch,
  test tampering, an embedded `conftest.py` that forces tests green, regression, missing fix,
  timeout, …). An early version of this check found and fixed a false accept. On a 7-task sample
  rebuilt from scratch on Linux, 147 of 147 cases matched ([VERIFY.md](submission/VERIFY.md)).
- **Validation per task.** The start state must fail the target tests and the reference patch must
  pass the whole suite; results are stored next to each task.
- **Omission audit for composites.** For 70 of 75 sub-requirements, a patch that leaves that part
  out is rejected by the hidden tests ([audit](docs/r4_composite_audit.md)).
- **Leak checks.** One commit in the image, no upstream history, no installed sqlglot, no hidden
  file in the image.

## Quick start

Requirements: Linux x86_64 or WSL2, Docker, Python ≥ 3.10, git.

```bash
pip install -r requirements-host.lock.txt
```

Rebuild the result tables from the committed raw results (no Docker, no API key):

```bash
python submission/scripts/collect_records.py
```
```bash
python submission/scripts/summarize_results.py
```

Rebuild one task from scratch, validate it and self-check the grader (Docker, about 15 minutes):

```bash
scripts/reproduce_one.sh 8762 local
```

Run one model on one task (set the provider key in your shell first):

```bash
python bench/round.py --run-id demo --instances sqlglot__pr8762 --condition haiku=anthropic/claude-haiku-5-5 --step-limit 40 --wall-time 900 --provider-budget 0.5
```

The full procedure, from mining candidate PRs to the tables, is in
[submission/PROCEDURE.md](submission/PROCEDURE.md).

## Layout

| Path | Content |
|---|---|
| `environment/` | Dockerfiles and pinned dependencies |
| `tasks/` | Candidate mining, task build and validation, prompts, instances, selection records |
| `hidden/<id>/` | Hidden tests, reference patch, test lists, validation runs |
| `eval/` | Grader, grader self-check, unit tests |
| `bench/` | mini-swe-agent configuration, round runner, command supervisor, monitor |
| `scripts/`, `.github/workflows/` | Image builds, round launchers, sharded GitHub Actions matrix and aggregation |
| `runs/`, `results/`, `logs/` | Raw evidence: trajectories, patches, per-test results, logs |
| `submission/` | Report, procedure, manifest, result tables and the scripts that generate them |
| `docs/` | Design notes, audits and development logs (some in Chinese) |

## Limitations

The tasks were selected and tuned during development and none is held out. Eight single-PR tasks
are also parts of composite tasks. Each task × model was run once. Most prompts were drafted with
AI assistance. Tasks come from public pull requests, so training-data exposure cannot be excluded.
Details are in the [report](submission/REPORT.md).

## AI assistance

Most code, prompts, audits and documents were produced with AI coding assistants (Claude Code and
Codex) under the author's direction. Development logs are in `docs/conversation_logs/`. Model
trajectories under `runs/` are benchmark data, not development logs.

## License

Code and documentation in this repository are released under the [MIT License](LICENSE). Task
material derived from sqlglot (source snapshots referenced by commit, test files, reference
patches) remains under sqlglot's MIT License; see [NOTICE](NOTICE).
