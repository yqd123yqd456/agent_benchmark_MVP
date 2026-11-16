# Round dev20_gha_20261116/sqlglot__pr8369__haiku/d1

Finished 2026-11-16T01:51:04Z; wall time 65 s; total API cost $0.0044 (per provider: {'haiku': 0.004412}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8369 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 9 | 0.004345465 | 26.5 | 21.73 | 4.75 | 0 | 23.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 9 | 0.004345 | 26.5 | 23.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (12 samples)
- Max 1-min load: 1.4248046875; min available memory: 13929 MB; max container CPU: 209.24%; max container memory: 671MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

