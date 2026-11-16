# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr6814__haiku/d1

Finished 2026-11-16T04:53:52Z; wall time 129 s; total API cost $0.0104 (per provider: {'haiku': 0.010424}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr6814 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 12 | 0.010357084999999999 | 56.1 | 43.66 | 12.36 | 0 | 40.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 12 | 0.010357 | 56.1 | 40.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (24 samples)
- Max 1-min load: 2.2998046875; min available memory: 14086 MB; max container CPU: 203.53%; max container memory: 674MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

