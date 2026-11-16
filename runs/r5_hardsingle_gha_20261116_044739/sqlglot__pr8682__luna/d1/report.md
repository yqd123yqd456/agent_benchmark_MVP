# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8682__luna/d1

Finished 2026-11-16T04:54:19Z; wall time 196 s; total API cost $0.0169 (per provider: {'luna': 0.016871}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8682 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 26 | 0.016852225000000002 | 145.7 | 131.9 | 13.63 | 0 | 30.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 26 | 0.016852 | 145.7 | 30.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (38 samples)
- Max 1-min load: 2.0087890625; min available memory: 13526 MB; max container CPU: 203.68%; max container memory: 1.054GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

