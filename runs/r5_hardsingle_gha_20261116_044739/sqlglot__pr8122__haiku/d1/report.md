# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8122__haiku/d1

Finished 2026-11-16T04:58:18Z; wall time 117 s; total API cost $0.0122 (per provider: {'haiku': 0.012226}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8122 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 18 | 0.012159165 | 55.8 | 45.15 | 10.49 | 0 | 37.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 18 | 0.012159 | 55.8 | 37.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (22 samples)
- Max 1-min load: 1.470703125; min available memory: 14252 MB; max container CPU: 204.75%; max container memory: 654.2MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

