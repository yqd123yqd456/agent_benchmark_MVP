# Round dev20_gha_20261116/sqlglot__pr8389__sonnet/d1

Finished 2026-11-16T01:55:45Z; wall time 286 s; total API cost $0.1085 (per provider: {'sonnet': 0.10855}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sonnet | sqlglot__pr8389 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 12 | 0.1072096 | 240.7 | 46.24 | 194.37 | 0 | 28.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| sonnet | anthropic/claude-sonnet-5-5 | 1 | 1 | 1 | 0 | 12 | 0.10721 | 240.7 | 28.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (56 samples)
- Max 1-min load: 3.205078125; min available memory: 12913 MB; max container CPU: 207.57%; max container memory: 1.654GiB
- API retry log lines per condition: {'sonnet': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

