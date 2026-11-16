# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8682__mini54/d1

Finished 2026-11-16T04:59:04Z; wall time 105 s; total API cost $0.1023 (per provider: {'mini54': 0.102314}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr8682 | 1 | RepeatedFormatError | False | empty_patch | False | 0/2 |  | 35 | 0.10215855 | 85.7 | 74.32 | 11.02 | 0 |  |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 0 | 0 | 0 | 35 | 0.102159 | 85.7 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (20 samples)
- Max 1-min load: 1.28662109375; min available memory: 14261 MB; max container CPU: 71.88%; max container memory: 47.38MiB
- API retry log lines per condition: {'mini54': 1}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

