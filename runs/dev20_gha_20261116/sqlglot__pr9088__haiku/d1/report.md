# Round dev20_gha_20261116/sqlglot__pr9088__haiku/d1

Finished 2026-11-16T01:55:35Z; wall time 105 s; total API cost $0.0086 (per provider: {'haiku': 0.008622}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr9088 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 19 | 0.00855529 | 45.5 | 38.41 | 7.04 | 0 | 40.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 19 | 0.008555 | 45.5 | 40.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (20 samples)
- Max 1-min load: 2.26123046875; min available memory: 13267 MB; max container CPU: 207.09%; max container memory: 1.286GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

