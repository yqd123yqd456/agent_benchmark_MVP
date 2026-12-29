# Round r6_rollouts_gha_20261229_054939/sqlglot__w8795_8694__mini54_r2/d1

Finished 2026-12-29T05:57:36Z; wall time 95 s; total API cost $0.1847 (per provider: {'mini54_r2': 0.184661}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r2 | sqlglot__w8795_8694 | 1 | RepeatedFormatError | False | empty_patch | False | 0/7 |  | 31 | 0.18450570000000002 | 73.9 | 66.07 | 7.63 | 0 |  |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r2 | openai/gpt-5.4-mini | 1 | 0 | 0 | 0 | 31 | 0.184506 | 73.9 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (18 samples)
- Max 1-min load: 0.50634765625; min available memory: 14331 MB; max container CPU: 34.01%; max container memory: 1.738MiB
- API retry log lines per condition: {'mini54_r2': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

