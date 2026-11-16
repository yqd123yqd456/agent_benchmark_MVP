# Round clean50b_gha_20261116_055636/sqlglot__pr8879__haiku/d1

Finished 2026-11-16T06:04:44Z; wall time 96 s; total API cost $0.0029 (per provider: {'haiku': 0.002853}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8879 | 1 | Submitted | True | resolved | True | 4/4 | 0 | 9 | 0.00278634 | 46.8 | 15.79 | 30.96 | 0 | 36.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 9 | 0.002786 | 46.8 | 36.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (18 samples)
- Max 1-min load: 2.69384765625; min available memory: 13409 MB; max container CPU: 202.82%; max container memory: 1.135GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

