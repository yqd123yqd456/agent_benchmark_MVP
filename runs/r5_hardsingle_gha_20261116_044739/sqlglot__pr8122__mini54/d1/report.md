# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8122__mini54/d1

Finished 2026-11-16T04:53:50Z; wall time 137 s; total API cost $0.1338 (per provider: {'mini54': 0.133796}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr8122 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 22 | 0.13364115000000001 | 78.6 | 55.75 | 22.65 | 0 | 38.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 22 | 0.133641 | 78.6 | 38.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (26 samples)
- Max 1-min load: 1.59033203125; min available memory: 14251 MB; max container CPU: 202.67%; max container memory: 664.1MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

