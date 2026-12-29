# Round r6_rollouts_gha_20261229_054939/sqlglot__w8667_8674__mini54_r4/d1

Finished 2026-12-29T05:59:24Z; wall time 74 s; total API cost $0.1983 (per provider: {'mini54_r4': 0.198323}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | sqlglot__w8667_8674 | 1 | RepeatedFormatError | False | empty_patch | False | 0/12 |  | 30 | 0.19816740000000008 | 56.4 | 47.23 | 9.0 | 0 |  |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | openai/gpt-5.4-mini | 1 | 0 | 0 | 0 | 30 | 0.198167 | 56.4 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (14 samples)
- Max 1-min load: 0.66455078125; min available memory: 14268 MB; max container CPU: 71.49%; max container memory: 52.7MiB
- API retry log lines per condition: {'mini54_r4': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

