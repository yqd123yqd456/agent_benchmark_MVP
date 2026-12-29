# Round r6_rollouts_gha_20261229_054939/sqlglot__w8795_8694__mini54_r6/d1

Finished 2026-12-29T06:04:47Z; wall time 105 s; total API cost $0.2123 (per provider: {'mini54_r6': 0.212338}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r6 | sqlglot__w8795_8694 | 1 | RepeatedFormatError | False | empty_patch | False | 0/7 |  | 34 | 0.21218294999999998 | 81.2 | 69.46 | 11.54 | 0 |  |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r6 | openai/gpt-5.4-mini | 1 | 0 | 0 | 0 | 34 | 0.212183 | 81.2 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (20 samples)
- Max 1-min load: 1.96337890625; min available memory: 14287 MB; max container CPU: 44.96%; max container memory: 51.11MiB
- API retry log lines per condition: {'mini54_r6': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

