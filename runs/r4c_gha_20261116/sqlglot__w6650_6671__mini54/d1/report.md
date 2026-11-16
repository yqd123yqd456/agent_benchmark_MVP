# Round r4c_gha_20261116/sqlglot__w6650_6671__mini54/d1

Finished 2026-11-16T03:51:12Z; wall time 167 s; total API cost $0.1974 (per provider: {'mini54': 0.197398}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__w6650_6671 | 1 | Submitted | True | fail_and_regression | False | 1/4 | 4 | 31 | 0.1972431 | 109.5 | 80.29 | 28.81 | 0 | 32.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 31 | 0.197243 | 109.5 | 32.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (32 samples)
- Max 1-min load: 2.90576171875; min available memory: 13378 MB; max container CPU: 396.53%; max container memory: 1.274GiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

