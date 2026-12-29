# Round r6_rollouts_gha_20261229_054939/sqlglot__w6650_6671__mini54_r6/d1

Finished 2026-12-29T06:04:09Z; wall time 135 s; total API cost $0.2461 (per provider: {'mini54_r6': 0.246055}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r6 | sqlglot__w6650_6671 | 1 | Submitted | True | fail_and_regression | False | 1/4 | 5 | 39 | 0.24589979999999997 | 103.5 | 93.91 | 9.31 | 0 | 17.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r6 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 39 | 0.2459 | 103.5 | 17.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (26 samples)
- Max 1-min load: 1.67333984375; min available memory: 14014 MB; max container CPU: 395.48%; max container memory: 995.5MiB
- API retry log lines per condition: {'mini54_r6': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

