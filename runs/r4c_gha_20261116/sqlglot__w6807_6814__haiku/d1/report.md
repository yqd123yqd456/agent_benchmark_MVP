# Round r4c_gha_20261116/sqlglot__w6807_6814__haiku/d1

Finished 2026-11-16T03:54:04Z; wall time 387 s; total API cost $0.0642 (per provider: {'haiku': 0.064239}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__w6807_6814 | 1 | Submitted | True | resolved | True | 6/6 | 0 | 54 | 0.06417177000000002 | 340.0 | 208.23 | 131.21 | 0 | 28.5 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 54 | 0.064172 | 340.0 | 28.5 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (76 samples)
- Max 1-min load: 4.5185546875; min available memory: 13940 MB; max container CPU: 396.91%; max container memory: 964.8MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

