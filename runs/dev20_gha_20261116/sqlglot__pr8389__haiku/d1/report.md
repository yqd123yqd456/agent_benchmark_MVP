# Round dev20_gha_20261116/sqlglot__pr8389__haiku/d1

Finished 2026-11-16T01:50:57Z; wall time 305 s; total API cost $0.0192 (per provider: {'haiku': 0.019205}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8389 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 29 | 0.019138249999999996 | 257.7 | 93.78 | 163.67 | 0 | 29.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 29 | 0.019138 | 257.7 | 29.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (60 samples)
- Max 1-min load: 1.56689453125; min available memory: 13612 MB; max container CPU: 207.79%; max container memory: 837.4MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

