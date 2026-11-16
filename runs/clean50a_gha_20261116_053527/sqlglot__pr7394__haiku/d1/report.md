# Round clean50a_gha_20261116_053527/sqlglot__pr7394__haiku/d1

Finished 2026-11-16T05:44:54Z; wall time 106 s; total API cost $0.0069 (per provider: {'haiku': 0.006862}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr7394 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 14 | 0.006794874999999999 | 48.4 | 36.63 | 11.67 | 0 | 31.5 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 14 | 0.006795 | 48.4 | 31.5 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (20 samples)
- Max 1-min load: 1.67626953125; min available memory: 14187 MB; max container CPU: 201.23%; max container memory: 656MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

