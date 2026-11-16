# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8574__mini54/d1

Finished 2026-11-16T04:54:26Z; wall time 104 s; total API cost $0.0675 (per provider: {'mini54': 0.067497}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr8574 | 1 | Submitted | True | regression | False | 2/2 | 1 | 14 | 0.06734144999999998 | 48.4 | 36.98 | 11.29 | 0 | 30.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 14 | 0.067341 | 48.4 | 30.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (20 samples)
- Max 1-min load: 1.4326171875; min available memory: 13464 MB; max container CPU: 201.52%; max container memory: 1.077GiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

