# Round dev20_gha_20261116/sqlglot__pr8044__haiku/d1

Finished 2026-11-16T01:49:34Z; wall time 156 s; total API cost $0.0180 (per provider: {'haiku': 0.017993}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8044 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 20 | 0.017926450000000003 | 100.0 | 89.44 | 10.41 | 0 | 34.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 20 | 0.017926 | 100.0 | 34.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (30 samples)
- Max 1-min load: 1.525390625; min available memory: 14124 MB; max container CPU: 207.77%; max container memory: 730.7MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

