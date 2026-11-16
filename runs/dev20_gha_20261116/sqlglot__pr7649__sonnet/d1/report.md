# Round dev20_gha_20261116/sqlglot__pr7649__sonnet/d1

Finished 2026-11-16T01:46:17Z; wall time 145 s; total API cost $0.1655 (per provider: {'sonnet': 0.165485}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sonnet | sqlglot__pr7649 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 15 | 0.16414520000000005 | 98.1 | 70.36 | 27.71 | 0 | 23.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| sonnet | anthropic/claude-sonnet-5-5 | 1 | 1 | 1 | 0 | 15 | 0.164145 | 98.1 | 23.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (28 samples)
- Max 1-min load: 1.11669921875; min available memory: 12651 MB; max container CPU: 202.1%; max container memory: 1.647GiB
- API retry log lines per condition: {'sonnet': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

