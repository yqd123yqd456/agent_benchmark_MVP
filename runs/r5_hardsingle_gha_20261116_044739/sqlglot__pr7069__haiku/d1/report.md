# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr7069__haiku/d1

Finished 2026-11-16T04:57:42Z; wall time 86 s; total API cost $0.0058 (per provider: {'haiku': 0.005787}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr7069 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 12 | 0.005720159999999999 | 39.2 | 27.84 | 11.22 | 0 | 30.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 12 | 0.00572 | 39.2 | 30.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (16 samples)
- Max 1-min load: 1.1796875; min available memory: 14109 MB; max container CPU: 208.26%; max container memory: 734.6MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

