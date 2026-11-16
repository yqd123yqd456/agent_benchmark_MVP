# Round dev20_gha_20261116/sqlglot__pr6665__haiku/d1

Finished 2026-11-16T01:53:38Z; wall time 216 s; total API cost $0.0166 (per provider: {'haiku': 0.016583}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr6665 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 25 | 0.016516289999999996 | 168.9 | 73.95 | 94.78 | 0 | 23.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 25 | 0.016516 | 168.9 | 23.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (42 samples)
- Max 1-min load: 1.251953125; min available memory: 13523 MB; max container CPU: 202.12%; max container memory: 773.8MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

