# Round dev20_gha_20261116/sqlglot__pr8825__sonnet/d1

Finished 2026-11-16T01:49:48Z; wall time 75 s; total API cost $0.0372 (per provider: {'sonnet': 0.037204}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sonnet | sqlglot__pr8825 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 5 | 0.035863900000000004 | 17.4 | 12.54 | 4.84 | 0 | 37.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| sonnet | anthropic/claude-sonnet-5-5 | 1 | 1 | 1 | 0 | 5 | 0.035864 | 17.4 | 37.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (14 samples)
- Max 1-min load: 1.740234375; min available memory: 13209 MB; max container CPU: 201.99%; max container memory: 1.326GiB
- API retry log lines per condition: {'sonnet': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

