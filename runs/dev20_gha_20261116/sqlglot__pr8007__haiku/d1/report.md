# Round dev20_gha_20261116/sqlglot__pr8007__haiku/d1

Finished 2026-11-16T01:45:34Z; wall time 228 s; total API cost $0.0140 (per provider: {'haiku': 0.013962}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8007 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 18 | 0.013894564999999998 | 173.8 | 62.49 | 111.17 | 0 | 33.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 18 | 0.013895 | 173.8 | 33.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (44 samples)
- Max 1-min load: 2.67431640625; min available memory: 12755 MB; max container CPU: 205.03%; max container memory: 1.648GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

