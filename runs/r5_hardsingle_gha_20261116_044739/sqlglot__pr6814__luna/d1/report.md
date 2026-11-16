# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr6814__luna/d1

Finished 2026-11-16T04:59:41Z; wall time 227 s; total API cost $0.0145 (per provider: {'luna': 0.014501}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr6814 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 26 | 0.014482624999999999 | 160.4 | 145.97 | 14.21 | 0 | 41.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 26 | 0.014483 | 160.4 | 41.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (44 samples)
- Max 1-min load: 2.869140625; min available memory: 14253 MB; max container CPU: 205.42%; max container memory: 664.7MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

