# Round dev20_gha_20261116/sqlglot__pr6665__sonnet/d1

Finished 2026-11-16T01:56:05Z; wall time 145 s; total API cost $0.1638 (per provider: {'sonnet': 0.163805}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sonnet | sqlglot__pr6665 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 20 | 0.16246519999999998 | 100.8 | 67.64 | 33.03 | 0 | 23.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| sonnet | anthropic/claude-sonnet-5-5 | 1 | 1 | 1 | 0 | 20 | 0.162465 | 100.8 | 23.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (28 samples)
- Max 1-min load: 1.03857421875; min available memory: 13697 MB; max container CPU: 205.94%; max container memory: 887.2MiB
- API retry log lines per condition: {'sonnet': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

