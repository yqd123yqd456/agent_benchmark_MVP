# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr7463__haiku/d1

Finished 2026-11-16T04:59:43Z; wall time 125 s; total API cost $0.0154 (per provider: {'haiku': 0.015375}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr7463 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 19 | 0.015307564999999999 | 80.1 | 69.85 | 10.21 | 0 | 21.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 19 | 0.015308 | 80.1 | 21.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (24 samples)
- Max 1-min load: 0.48193359375; min available memory: 14010 MB; max container CPU: 204.82%; max container memory: 604.2MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

