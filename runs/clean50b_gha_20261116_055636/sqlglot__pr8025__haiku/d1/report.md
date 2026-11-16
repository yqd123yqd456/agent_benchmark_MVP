# Round clean50b_gha_20261116_055636/sqlglot__pr8025__haiku/d1

Finished 2026-11-16T06:01:24Z; wall time 116 s; total API cost $0.0037 (per provider: {'haiku': 0.003731}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8025 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 5 | 0.0036641899999999995 | 76.2 | 18.45 | 57.73 | 0 | 21.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 5 | 0.003664 | 76.2 | 21.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (22 samples)
- Max 1-min load: 0.92724609375; min available memory: 13521 MB; max container CPU: 205.28%; max container memory: 848.4MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

