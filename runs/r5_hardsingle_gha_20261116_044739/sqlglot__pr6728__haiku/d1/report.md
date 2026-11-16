# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr6728__haiku/d1

Finished 2026-11-16T04:55:26Z; wall time 116 s; total API cost $0.0093 (per provider: {'haiku': 0.00934}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr6728 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 11 | 0.009272919999999999 | 60.9 | 50.54 | 10.3 | 0 | 34.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 11 | 0.009273 | 60.9 | 34.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (22 samples)
- Max 1-min load: 1.6357421875; min available memory: 13970 MB; max container CPU: 202.9%; max container memory: 788MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

