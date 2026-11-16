# Round dev20_gha_20261116/sqlglot__pr8260__sonnet/d1

Finished 2026-11-16T01:52:58Z; wall time 65 s; total API cost $0.0445 (per provider: {'sonnet': 0.044491}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sonnet | sqlglot__pr8260 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 8 | 0.0431505 | 22.6 | 18.69 | 3.89 | 0 | 22.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| sonnet | anthropic/claude-sonnet-5-5 | 1 | 1 | 1 | 0 | 8 | 0.043151 | 22.6 | 22.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (12 samples)
- Max 1-min load: 1.4951171875; min available memory: 13883 MB; max container CPU: 204.47%; max container memory: 644.4MiB
- API retry log lines per condition: {'sonnet': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

