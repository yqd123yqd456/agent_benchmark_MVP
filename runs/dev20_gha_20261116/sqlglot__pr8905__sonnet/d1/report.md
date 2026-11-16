# Round dev20_gha_20261116/sqlglot__pr8905__sonnet/d1

Finished 2026-11-16T01:56:58Z; wall time 116 s; total API cost $0.0603 (per provider: {'sonnet': 0.060341}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sonnet | sqlglot__pr8905 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 8 | 0.05900080000000001 | 38.3 | 22.25 | 16.03 | 0 | 54.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| sonnet | anthropic/claude-sonnet-5-5 | 1 | 1 | 1 | 0 | 8 | 0.059001 | 38.3 | 54.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (22 samples)
- Max 1-min load: 3.04541015625; min available memory: 13594 MB; max container CPU: 208.1%; max container memory: 1.108GiB
- API retry log lines per condition: {'sonnet': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

