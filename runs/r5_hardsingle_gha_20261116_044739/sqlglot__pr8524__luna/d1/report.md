# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8524__luna/d1

Finished 2026-11-16T04:59:10Z; wall time 187 s; total API cost $0.0081 (per provider: {'luna': 0.008063}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8524 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 19 | 0.008044389999999998 | 120.1 | 106.32 | 13.56 | 0 | 45.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 19 | 0.008044 | 120.1 | 45.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (36 samples)
- Max 1-min load: 2.39599609375; min available memory: 13737 MB; max container CPU: 203.66%; max container memory: 1.106GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

