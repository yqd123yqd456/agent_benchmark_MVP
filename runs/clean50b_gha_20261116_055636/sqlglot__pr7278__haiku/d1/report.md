# Round clean50b_gha_20261116_055636/sqlglot__pr7278__haiku/d1

Finished 2026-11-16T06:03:15Z; wall time 106 s; total API cost $0.0063 (per provider: {'haiku': 0.006257}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr7278 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 12 | 0.006189735 | 58.2 | 30.8 | 27.35 | 0 | 24.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 12 | 0.00619 | 58.2 | 24.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (20 samples)
- Max 1-min load: 1.263671875; min available memory: 13892 MB; max container CPU: 209.96%; max container memory: 665.3MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

