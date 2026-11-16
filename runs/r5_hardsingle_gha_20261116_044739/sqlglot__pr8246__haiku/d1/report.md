# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8246__haiku/d1

Finished 2026-11-16T04:53:17Z; wall time 137 s; total API cost $0.0115 (per provider: {'haiku': 0.011498}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8246 | 1 | Submitted | True | resolved | True | 3/3 | 0 | 14 | 0.011431465 | 95.0 | 47.27 | 47.64 | 0 | 22.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 14 | 0.011431 | 95.0 | 22.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (26 samples)
- Max 1-min load: 1.78515625; min available memory: 12737 MB; max container CPU: 202.13%; max container memory: 1.655GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

