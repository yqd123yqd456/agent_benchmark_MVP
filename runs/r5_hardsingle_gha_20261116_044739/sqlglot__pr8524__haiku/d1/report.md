# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8524__haiku/d1

Finished 2026-11-16T04:54:03Z; wall time 138 s; total API cost $0.0109 (per provider: {'haiku': 0.010906}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8524 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 16 | 0.010838975 | 72.7 | 51.8 | 20.83 | 0 | 45.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 16 | 0.010839 | 72.7 | 45.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (26 samples)
- Max 1-min load: 1.50732421875; min available memory: 13579 MB; max container CPU: 210.62%; max container memory: 1.117GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

