# Round r6_rollouts_gha_20261229_054939/sqlglot__w6807_6814__mini54_r1/d1

Finished 2026-12-29T05:54:57Z; wall time 78 s; total API cost $0.1587 (per provider: {'mini54_r1': 0.158692}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r1 | sqlglot__w6807_6814 | 1 | RepeatedFormatError | False | empty_patch | False | 0/6 |  | 31 | 0.1585365 | 52.6 | 44.97 | 7.42 | 0 |  |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r1 | openai/gpt-5.4-mini | 1 | 0 | 0 | 0 | 31 | 0.158536 | 52.6 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (14 samples)
- Max 1-min load: 2.8828125; min available memory: 14280 MB; max container CPU: 30.93%; max container memory: 8.906MiB
- API retry log lines per condition: {'mini54_r1': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

