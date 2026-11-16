# Procedure: from upstream pull requests to the result tables

One page for the four stages: task generation, evaluation, scoring, benchmarking. Every step names
the script, the command and what was actually recorded when it was run. Steps that depend on the
final 100-task list carry a **PLACEHOLDER**; they are filled in after the manifest is frozen.

State on 2026-11-16. Current counts are always in [tasks/manifest.md](tasks/manifest.md) and
[results/summary.md](results/summary.md).

Prerequisites: Linux x86_64 or WSL2, Docker, Python ≥ 3.10, git.
`pip install -r requirements-host.lock.txt`, then `git clone https://github.com/tobymao/sqlglot .cache/sqlglot`.

## 1. Task generation

| Step | Script and command | Recorded result |
|---|---|---|
| 1.1 List candidate PRs (static filter: one commit on main, changes `sqlglot/**.py` and `tests/` only) | `python tasks/list_candidates.py --repo-dir .cache/sqlglot`; `python tasks/fetch_pr_meta.py --out .cache/meta/prs_2026.jsonl` for titles and descriptions | 1,123 candidates (`tasks/rounds/r5_hardsingle_ledger.json`, field `stages`) |
| 1.2 Draw a batch by rule | Tiered singles: `tasks/select_round.py`. Composites: `tasks/select_windows.py`. Hard singles, round 5: `tasks/rounds/r5_pool.py`. Clean easy/mid: `tasks/select_clean50_a.py` (seeded) | Shortlists and pools under `tasks/rounds/` (`r3_shortlist.json`, `r4_windows.json`, `r5_hardpool.json`, `clean50_a_pool.json`); selection notes in the `*_selection.md` files |
| 1.3 Build the base images | `scripts/build_base.sh` and `scripts/build_base.sh legacy` | Python 3.12.16; installed packages equal `environment/expected-freeze*.txt` (rebuilt on 2026-11-16) |
| 1.4 Build and validate one task: snapshot of the base commit, hidden tests, reference patch, base and reference test runs, leak check | Single PR: `python3 tasks/build_task.py --repo-dir .cache/sqlglot --pr <N> --base-runs 2 --runs 2`. Composite: `... --window <first-PR> <last-PR>`. Batches: `scripts/build_many.sh`, `scripts/build_windows.sh`, `scripts/clean50_a_build.sh` | Per task: `hidden/<id>/spec.json` (test lists, validation summary, leak check) and `hidden/<id>/validation/`. 97 instances built; counts by validation depth in `tasks/manifest.json` |
| 1.5 Write the prompt | Material: `tasks/source_pack.py` (single), `tasks/window_pack.py` (composite). Prompt file: `tasks/prompts/<id>.md` | Among the 92 selected tasks: 18 hand-written, 5 hand-written from the hidden tests, 69 AI-drafted |
| 1.6 Check that every example quoted in the prompt is true on the base and reference states | `python tasks/verify_prompt_examples.py --instance-id <id>` | `hidden/<id>/prompt_examples_check.json` for most tasks (not the five early ones) |
| 1.7 Composite tasks only: check that omitting each member PR is detected | `python tasks/coverage_audit.py --out tasks/rounds/r4_composite_coverage.json` | 70 of 75 sub-requirements rejected when omitted; 5 with assertion evidence only |
| 1.8 Write the agent-facing dataset (public fields only) | `python tasks/make_dataset.py --name <name> --ids <ids>` | `dataset/<name>/test.jsonl` |
| 1.9 Build the final manifest | `python submission/scripts/build_manifest.py` (input: `tasks/selection_rules.json`) | 92 complete tasks, 8 pending slots, 5 excluded; 8 disclosed PR overlaps. **PLACEHOLDER: 100 complete tasks, status `frozen`** |

## 2. Evaluation

| Step | Script and command | Recorded result |
|---|---|---|
| 2.1 Grade one patch: fresh container without network, patch limited to `sqlglot/`, hidden tests replace `tests/`, full suite | `python3 eval/evaluate.py --instance-id <id> --patch-file <patch> --out-dir <dir>` (also `--reference`, `--empty`); the in-container part is `eval/container_eval.sh` | 216 model patches graded for the final table; each has `score.json`, `submitted.patch`, `applied.patch` and, when tests ran, `test_results.json` |
| 2.2 Grade a whole run directory | `python bench/score_run.py --run-dir <runs dir> --dataset <test.jsonl> --jobs 2` | Used by every local round |
| 2.3 Self-check the grader with patches of known outcome (empty, not a diff, test tampering, embedded `conftest.py`, regression, missing fix, timeout, …) | `python eval/selfcheck.py --instance-id <id> --out-dir <dir>` | 81 of 81 cases on five early tasks (grader 1.0), 21 of 21 on one task (grader 1.1). **PLACEHOLDER: result on a sample of the selected tasks under grader 1.4** (see `VERIFY.md` when present) |
| 2.4 Recheck one task on a new machine | `scripts/reproduce_one.sh <PR> <platform>`; on Actions: `scripts/actions_selfcheck.py` | Every Actions shard rebuilt its images and graded the reference patch before the model runs. **PLACEHOLDER: local rebuild on Linux** (see `VERIFY.md` when present) |

## 3. Scoring

| Step | Where | Recorded result |
|---|---|---|
| 3.1 Category and score in [0, 1] from per-test results | `grade()` in `eval/evaluate.py`: `resolved` = all FAIL_TO_PASS and PASS_TO_PASS tests pass and no other test fails; score = share of FAIL_TO_PASS tests passing, 0 on any regression | Grader version 1.4 |
| 3.2 Unit tests of the rule | `python -m unittest eval/test_grade.py` | 6 cases |
| 3.3 Bring older records to the final grader | `python submission/scripts/collect_records.py` (offline re-grade from stored per-test results) | 121 records re-graded, 0 changed category ([REGRADE.md](REGRADE.md)) |

## 4. Benchmarking

Conditions and limits are fixed in [configs/final_protocol.json](configs/final_protocol.json):
`openai/gpt-6-luna`, `anthropic/claude-haiku-5-5`, `openai/gpt-5.4-mini`; mini-swe-agent 2.4.6 with
`bench/configs/sqlglot.yaml`; 40 steps / 900 s for single-PR tasks, 150 steps / 2400 s for composites.

| Step | Script and command | Recorded result |
|---|---|---|
| 4.1 Pipeline test without a model | `python bench/round.py --run-id test --instances <ids> --condition a=scripted --scripted-config bench/configs/scripted_empty_submit.yaml`; `bench/test_runtime.py` | Runs `runtime_v2_*` and `scripted_*` (evidence archive) |
| 4.2 Model access check | `python bench/check_model.py` (run automatically before a round) | `model_check_*.json` in every run directory |
| 4.3 Local round: several models on a task list, concurrent agents, then grading | `python bench/round.py --run-id <id> --instances <ids> --condition luna=openai/gpt-6-luna --condition haiku=anthropic/claude-haiku-5-5 --condition mini54=openai/gpt-5.4-mini --step-limit 40 --wall-time 900 --provider-budget <USD>` | See the run table below |
| 4.4 GitHub Actions round: one task × model per runner, driven by a manifest | `gh workflow run bench-matrix.yml -f mode=run -f sha=<commit> -f run_id=<id> -f manifest=tasks/rounds/<round>_actions.json`; sharding in `scripts/actions_shard.py`; summary in `scripts/actions_aggregate.py` | See the run table below |
| 4.5 Collect all records, choose one per task × condition, build tables | `python submission/scripts/collect_records.py`, then `summarize_results.py`, `evidence_manifest.py`, `check_submission.py` | 277 records collected; 216 of 300 in the final table |
| 4.6 Final run of the three conditions on all 100 tasks | **PLACEHOLDER: `tasks/rounds/final_single_actions.json` and `tasks/rounds/final_composite_actions.json`** (two manifests because the limits differ by kind), generated from the frozen manifest; budgets to be set by the project owner | **PLACEHOLDER: 300 of 300 records** |

### Runs behind the current table

| Run | Where | Tasks × conditions | Limits | Grader at run time | Used for |
|---|---|---|---|---|---|
| `r3_hl10_20261116_003253_a`, `_b` | Codespaces | 10 tiered singles × luna, haiku | 40 / 900 s | 1.3 | luna, haiku on easy and mid tiers |
| `dev20_gha_20261116` | Actions runs 43787401954, 43790532814 | 20 development tasks × luna, haiku, sonnet | 40 / 900 s | 1.3 | luna, haiku on the hard tier and the early tasks; sonnet reported separately |
| `r4_hardsingle_20261116_022738` | Codespace | 15 hard singles × luna, haiku | 40 / 900 s | 1.3 | luna, haiku on round-4 hard singles |
| `mini54_20261116_035644_a`, `_b` | Codespaces | 35 singles × mini54 | 40 / 900 s | 1.4 | mini54 on all singles |
| `r4c_gha_20261116` | Actions run 43799919407 | 14 composites × mini54, luna, haiku | 150 / 2400 s | 1.4 | all three on composites |
| `r5_hardsingle_gha_20261116_044739` | Actions run 43806205001 | 23 hard singles × luna, haiku, mini54 | 40 / 900 s | 1.4 | all three on round-5 hard singles |

Recorded but not used: `r3_hard_*` (later repeats of tasks already covered), `r2_codespace_*`
(older runtime), `mini54_20261116_034221_*` (aborted). Finished on Actions but not committed when
this page was written: a composite replicate (run 43803133386).

### Results so far (one run per task and model, grader 1.4)

| Group | Tasks scored | gpt-5.4-mini | claude-haiku-5-5 | gpt-6-luna |
|---|---|---|---|---|
| Composite | 14 | 1 | 13 | 8 |
| Hard single | 43 | 7 | 40 | 33 |
| Early development single | 5 | 2 | 5 | 5 |
| Mid single | 5 | 3 | 4 | 4 |
| Easy single | 5 | 5 | 5 | 5 |
| **All scored** | **72** | **18** | **67** | **55** |
| Clean easy/mid, batch A | **PLACEHOLDER** (20 tasks delivered, not run) | | | |
| Clean easy/mid, batch B | **PLACEHOLDER** (8 tasks not delivered) | | | |
| **All 100** | **PLACEHOLDER** | | | |

## Order of commands after any new task or run lands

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

The last command with `--strict` passes only when no placeholder on this page is left.
