# Round clean50b_gha_20261116_055636/sqlglot__pr8221__haiku/d1

Finished 2026-11-16T06:03:18Z; wall time 198 s; total API cost $0.0198 (per provider: {'haiku': 0.019759}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8221 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 29 | 0.019692229999999998 | 155.4 | 91.58 | 63.63 | 0 | 29.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 29 | 0.019692 | 155.4 | 29.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (38 samples)
- Max 1-min load: 1.65380859375; min available memory: 13802 MB; max container CPU: 207.45%; max container memory: 836.4MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

