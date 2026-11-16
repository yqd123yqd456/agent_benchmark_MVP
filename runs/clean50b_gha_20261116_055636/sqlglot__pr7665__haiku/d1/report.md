# Round clean50b_gha_20261116_055636/sqlglot__pr7665__haiku/d1

Finished 2026-11-16T06:03:39Z; wall time 68 s; total API cost $0.0022 (per provider: {'haiku': 0.002187}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr7665 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 4 | 0.0021198149999999997 | 12.5 | 9.17 | 3.35 | 0 | 36.5 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 4 | 0.00212 | 12.5 | 36.5 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (12 samples)
- Max 1-min load: 2.8837890625; min available memory: 14204 MB; max container CPU: 207.02%; max container memory: 655.1MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

