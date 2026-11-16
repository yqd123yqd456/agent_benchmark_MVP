# Round dev20_gha_20261116/sqlglot__pr7649__haiku/d1

Finished 2026-11-16T01:43:51Z; wall time 156 s; total API cost $0.0170 (per provider: {'haiku': 0.017025}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr7649 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 17 | 0.016957535 | 110.9 | 82.06 | 28.76 | 0 | 22.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 17 | 0.016958 | 110.9 | 22.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (30 samples)
- Max 1-min load: 1.2373046875; min available memory: 12697 MB; max container CPU: 206.33%; max container memory: 1.65GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

