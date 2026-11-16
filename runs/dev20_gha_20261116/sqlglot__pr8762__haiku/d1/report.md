# Round dev20_gha_20261116/sqlglot__pr8762__haiku/d1

Finished 2026-11-16T01:58:12Z; wall time 75 s; total API cost $0.0039 (per provider: {'haiku': 0.003947}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8762 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 9 | 0.0038798749999999996 | 22.2 | 16.0 | 6.21 | 0 | 31.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 9 | 0.00388 | 22.2 | 31.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (14 samples)
- Max 1-min load: 2.0654296875; min available memory: 13401 MB; max container CPU: 201.49%; max container memory: 1.103GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

