# Round r6_rollouts_gha_20261229_054939/sqlglot__w6650_6671__mini54_r8/d1

Finished 2026-12-29T06:07:03Z; wall time 85 s; total API cost $0.1172 (per provider: {'mini54_r8': 0.117205}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r8 | sqlglot__w6650_6671 | 1 | RepeatedFormatError | False | empty_patch | False | 0/4 |  | 24 | 0.11704950000000001 | 61.4 | 54.8 | 6.48 | 0 |  |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r8 | openai/gpt-5.4-mini | 1 | 0 | 0 | 0 | 24 | 0.11705 | 61.4 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (16 samples)
- Max 1-min load: 1.64599609375; min available memory: 14540 MB; max container CPU: 77.63%; max container memory: 31.98MiB
- API retry log lines per condition: {'mini54_r8': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

