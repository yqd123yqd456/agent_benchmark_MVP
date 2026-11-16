# Round r4c_gha_20261116/sqlglot__w9020_9024__haiku/d1

Finished 2026-11-16T04:02:02Z; wall time 445 s; total API cost $0.1479 (per provider: {'haiku': 0.147865}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__w9020_9024 | 1 | Submitted | True | resolved | True | 7/7 | 0 | 57 | 0.14779838499999998 | 405.0 | 268.17 | 136.37 | 0 | 28.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 57 | 0.147798 | 405.0 | 28.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (88 samples)
- Max 1-min load: 3.8056640625; min available memory: 12475 MB; max container CPU: 399.06%; max container memory: 2.288GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

