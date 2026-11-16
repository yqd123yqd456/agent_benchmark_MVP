# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8897__haiku/d1

Finished 2026-11-16T04:57:12Z; wall time 357 s; total API cost $0.0386 (per provider: {'haiku': 0.038584}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8897 | 1 | Submitted | True | resolved | True | 4/4 | 0 | 34 | 0.03851704500000001 | 306.1 | 150.45 | 155.43 | 0 | 37.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 34 | 0.038517 | 306.1 | 37.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (70 samples)
- Max 1-min load: 1.04150390625; min available memory: 12617 MB; max container CPU: 205.97%; max container memory: 1.676GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

