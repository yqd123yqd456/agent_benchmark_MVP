# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr7442__haiku/d1

Finished 2026-11-16T04:54:36Z; wall time 76 s; total API cost $0.0031 (per provider: {'haiku': 0.003109}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr7442 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 9 | 0.0030416950000000005 | 20.8 | 16.93 | 3.79 | 0 | 32.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 9 | 0.003042 | 20.8 | 32.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (14 samples)
- Max 1-min load: 1.41015625; min available memory: 14152 MB; max container CPU: 204.91%; max container memory: 710.4MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

