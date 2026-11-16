# Round dev20_gha_20261116/sqlglot__pr7631__sonnet/d1

Finished 2026-11-16T01:45:17Z; wall time 56 s; total API cost $0.0354 (per provider: {'sonnet': 0.035426}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sonnet | sqlglot__pr7631 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 5 | 0.034086200000000004 | 16.6 | 13.79 | 2.78 | 0 | 28.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| sonnet | anthropic/claude-sonnet-5-5 | 1 | 1 | 1 | 0 | 5 | 0.034086 | 16.6 | 28.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (10 samples)
- Max 1-min load: 2.02294921875; min available memory: 14249 MB; max container CPU: 202.74%; max container memory: 616MiB
- API retry log lines per condition: {'sonnet': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

