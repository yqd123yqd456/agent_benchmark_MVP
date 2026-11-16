# Round dev20_gha_20261116/sqlglot__pr7263__sonnet/d1

Finished 2026-11-16T01:43:29Z; wall time 65 s; total API cost $0.0620 (per provider: {'sonnet': 0.061967}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sonnet | sqlglot__pr7263 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 7 | 0.060627400000000005 | 24.7 | 18.83 | 5.8 | 0 | 25.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| sonnet | anthropic/claude-sonnet-5-5 | 1 | 1 | 1 | 0 | 7 | 0.060627 | 24.7 | 25.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (12 samples)
- Max 1-min load: 1.45849609375; min available memory: 13612 MB; max container CPU: 202.66%; max container memory: 704.8MiB
- API retry log lines per condition: {'sonnet': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

