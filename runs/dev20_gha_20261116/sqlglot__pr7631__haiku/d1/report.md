# Round dev20_gha_20261116/sqlglot__pr7631__haiku/d1

Finished 2026-11-16T01:44:19Z; wall time 66 s; total API cost $0.0030 (per provider: {'haiku': 0.002957}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr7631 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 6 | 0.0028904499999999997 | 18.5 | 15.65 | 2.78 | 0 | 26.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 6 | 0.00289 | 18.5 | 26.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (12 samples)
- Max 1-min load: 1.57666015625; min available memory: 14245 MB; max container CPU: 202.18%; max container memory: 644.5MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

