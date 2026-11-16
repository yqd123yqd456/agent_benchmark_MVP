# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8674__haiku/d1

Finished 2026-11-16T05:01:37Z; wall time 296 s; total API cost $0.0358 (per provider: {'haiku': 0.03583}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8674 | 1 | Submitted | True | resolved | True | 4/4 | 0 | 24 | 0.03576341500000001 | 252.5 | 137.92 | 114.47 | 0 | 30.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 24 | 0.035763 | 252.5 | 30.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (58 samples)
- Max 1-min load: 1.3974609375; min available memory: 12731 MB; max container CPU: 202.24%; max container memory: 1.511GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

