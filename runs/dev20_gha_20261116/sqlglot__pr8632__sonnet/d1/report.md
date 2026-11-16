# Round dev20_gha_20261116/sqlglot__pr8632__sonnet/d1

Finished 2026-11-16T01:56:48Z; wall time 107 s; total API cost $0.0638 (per provider: {'sonnet': 0.0638}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sonnet | sqlglot__pr8632 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 7 | 0.0624601 | 34.1 | 20.14 | 13.91 | 0 | 50.5 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| sonnet | anthropic/claude-sonnet-5-5 | 1 | 1 | 1 | 0 | 7 | 0.06246 | 34.1 | 50.5 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (20 samples)
- Max 1-min load: 1.88525390625; min available memory: 13699 MB; max container CPU: 201.85%; max container memory: 1.167GiB
- API retry log lines per condition: {'sonnet': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

