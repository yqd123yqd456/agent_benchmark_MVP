# Round r6_rollouts_gha_20261229_054939/sqlglot__w9020_9024__mini54_r8/d1

Finished 2026-12-29T06:22:33Z; wall time 125 s; total API cost $0.1689 (per provider: {'mini54_r8': 0.168885}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r8 | sqlglot__w9020_9024 | 1 | RepeatedFormatError | False | empty_patch | False | 0/7 |  | 40 | 0.1687293 | 99.3 | 74.6 | 24.43 | 0 |  |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r8 | openai/gpt-5.4-mini | 1 | 0 | 0 | 0 | 40 | 0.168729 | 99.3 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (24 samples)
- Max 1-min load: 3.3837890625; min available memory: 14203 MB; max container CPU: 77.41%; max container memory: 66.87MiB
- API retry log lines per condition: {'mini54_r8': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

