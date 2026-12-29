# Round r6_rollouts_gha_20261229_054939/sqlglot__w6807_6814__mini54_r6/d1

Finished 2026-12-29T06:02:47Z; wall time 115 s; total API cost $0.1294 (per provider: {'mini54_r6': 0.1294}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r6 | sqlglot__w6807_6814 | 1 | Submitted | True | fail_and_regression | False | 0/6 | 658 | 28 | 0.1292448 | 59.7 | 52.19 | 7.34 | 0 | 33.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r6 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 28 | 0.129245 | 59.7 | 33.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (22 samples)
- Max 1-min load: 2.71435546875; min available memory: 13801 MB; max container CPU: 397.88%; max container memory: 743.8MiB
- API retry log lines per condition: {'mini54_r6': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

