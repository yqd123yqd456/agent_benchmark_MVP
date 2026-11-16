# Round dev20_gha_20261116/sqlglot__pr8769__haiku/d1

Finished 2026-11-16T01:59:52Z; wall time 85 s; total API cost $0.0019 (per provider: {'haiku': 0.001937}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8769 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 6 | 0.0018704949999999998 | 35.6 | 8.66 | 26.94 | 0 | 30.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 6 | 0.00187 | 35.6 | 30.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (16 samples)
- Max 1-min load: 2.06884765625; min available memory: 13506 MB; max container CPU: 202.95%; max container memory: 1.002GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

