# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr7187__mini54/d1

Finished 2026-11-16T04:52:33Z; wall time 96 s; total API cost $0.1117 (per provider: {'mini54': 0.111682}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7187 | 1 | Submitted | True | fail_and_regression | False | 0/1 | 1 | 24 | 0.11152709999999998 | 50.6 | 42.88 | 7.58 | 0 | 23.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 24 | 0.111527 | 50.6 | 23.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (18 samples)
- Max 1-min load: 1.576171875; min available memory: 13969 MB; max container CPU: 201.94%; max container memory: 688.4MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

