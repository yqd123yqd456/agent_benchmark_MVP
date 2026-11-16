# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8524__mini54/d1

Finished 2026-11-16T04:56:02Z; wall time 116 s; total API cost $0.0516 (per provider: {'mini54': 0.051594}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr8524 | 1 | Submitted | True | fail_and_regression | False | 0/2 | 2 | 11 | 0.051438899999999996 | 39.6 | 28.98 | 10.55 | 0 | 57.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 11 | 0.051439 | 39.6 | 57.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (22 samples)
- Max 1-min load: 2.73681640625; min available memory: 13782 MB; max container CPU: 202.06%; max container memory: 1.102GiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

