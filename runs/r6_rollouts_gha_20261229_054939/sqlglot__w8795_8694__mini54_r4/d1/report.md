# Round r6_rollouts_gha_20261229_054939/sqlglot__w8795_8694__mini54_r4/d1

Finished 2026-12-29T06:01:02Z; wall time 96 s; total API cost $0.2333 (per provider: {'mini54_r4': 0.233309}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | sqlglot__w8795_8694 | 1 | RepeatedFormatError | False | empty_patch | False | 0/7 |  | 31 | 0.23315355000000001 | 75.2 | 65.94 | 9.08 | 0 |  |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | openai/gpt-5.4-mini | 1 | 0 | 0 | 0 | 31 | 0.233154 | 75.2 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (18 samples)
- Max 1-min load: 2.3349609375; min available memory: 14276 MB; max container CPU: 76.4%; max container memory: 26.28MiB
- API retry log lines per condition: {'mini54_r4': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

