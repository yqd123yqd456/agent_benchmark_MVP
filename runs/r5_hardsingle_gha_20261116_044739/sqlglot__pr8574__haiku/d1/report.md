# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8574__haiku/d1

Finished 2026-11-16T04:52:41Z; wall time 97 s; total API cost $0.0058 (per provider: {'haiku': 0.00577}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8574 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 7 | 0.005702975 | 51.9 | 27.71 | 24.18 | 0 | 29.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 7 | 0.005703 | 51.9 | 29.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (18 samples)
- Max 1-min load: 1.59912109375; min available memory: 12905 MB; max container CPU: 202.1%; max container memory: 1.418GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

