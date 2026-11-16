# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8897__luna/d1

Finished 2026-11-16T05:05:35Z; wall time 365 s; total API cost $0.0332 (per provider: {'luna': 0.033153}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8897 | 1 | LimitsExceeded | False | empty_patch | False | 0/4 |  | 40 | 0.033129030000000004 | 342.2 | 323.4 | 18.54 | 0 |  |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 0 | 0 | 0 | 40 | 0.033129 | 342.2 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (72 samples)
- Max 1-min load: 2.22265625; min available memory: 14293 MB; max container CPU: 68.42%; max container memory: 1.965MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

