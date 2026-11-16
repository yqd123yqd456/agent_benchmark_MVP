# Re-grading old patches with the final grader

The final grader is version 1.4 (`eval/evaluate.py`). Earlier rounds were graded with 1.0–1.3.
No model call is needed for any step on this page.

## What changed between grader versions

| Version | Change | Can it change an old result? |
|---|---|---|
| 1.1 | Path guards for patches that touch files outside `sqlglot/` | Only for such patches |
| 1.2 | CPU and memory limits configurable and recorded | No |
| 1.3 | Three stress tests excluded | No (they are in no task list) |
| 1.4 | A failing or erroring test outside the task's lists blocks `resolved` | Yes: `resolved` → `regression` only |

## Offline re-grade (done, no Docker)

`submission/scripts/collect_records.py` re-grades every record whose stored grader version is not
1.4 by calling the current `grade()` function on the stored per-test results
(`results/<run>/…/test_results.json`) and the task's current FAIL_TO_PASS / PASS_TO_PASS lists.
The original values stay in the `orig_*` columns of `results/all_records.csv`.

This is valid when the task image and hidden tests are the same as when the record was produced.
The script checks the git history of `hidden/<task>/tests.tar` and marks each record:

| `regrade` value | Meaning | Records on 2026-11-16 |
|---|---|---|
| `not_needed` | graded with 1.4 originally | 153 |
| `offline_ok` | re-graded offline; hidden tests unchanged since the run | 121 (0 changed category) |
| `not_needed_no_test_run` | empty or invalid patch: no tests ran, category does not depend on the grader | 3 |
| `offline_invalid_tests_changed_after_run` | hidden tests changed after the run: needs a container re-grade | 0 |
| `offline_unverified_test_history` | git history not available | 0 |

```bash
python submission/scripts/collect_records.py
```

## Container re-grade (exact, needs Docker, not run by this audit)

Use this to confirm the offline result or for a record marked invalid. It re-applies the stored
patch in a fresh container and reruns the whole suite. Replace the three names; the patch path is
the `submitted.patch` next to the record's `score_file` in `results/per_task.csv`.

```bash
python3 eval/evaluate.py --instance-id <task_id> --patch-file <dir of score_file>/submitted.patch --out-dir results/regrade_1.4/<condition>/<task_id>
```

The task image must exist first (`scripts/build_base.sh`, `scripts/build_base.sh legacy`, then
`python3 tasks/build_task.py --repo-dir .cache/sqlglot --pr <N>`).

## Records that need a new agent run, not a re-grade

| Case | Why a re-grade is not enough |
|---|---|
| `sqlglot__w9020_9024` | New task (new start state) that replaced `w9026_9024`; old trajectories worked on a different repository state. Already rerun in `r4c_gha_20261116`. |
| Any task whose prompt or start state changes before the freeze | The agent input changed; the old patch answers a different task. None among the 92 selected tasks on 2026-11-16. |
| Records from the aborted `mini54_20261116_034221_*` rounds | A tighter cost cap applied than for the other models. Already rerun in `mini54_20261116_035644_*`. |
| Records from `r2_codespace_20261115_222042` | Older runtime protocol (different command handling). Not used; both tasks have later records under the current runtime. |
| The 60 missing records of the 20 clean batch-A tasks | No patch exists yet (no model run). |
| All records of the 8 pending task slots | Tasks not delivered yet. |

`sqlglot__w6987_6991` moved to task version 2 (supplementary hidden tests, same agent input)
before its recorded runs, so its records are already version 2.
