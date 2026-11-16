# Round r4c_gha_20261116/sqlglot__w6987_6991__mini54/d1

Finished 2026-11-16T03:52:47Z; wall time 85 s; total API cost $0.0701 (per provider: {'mini54': 0.070072}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__w6987_6991 | 1 | Submitted | True | fail_and_regression | False | 3/4 | 5 | 18 | 0.0699171 | 49.9 | 40.84 | 8.93 | 0 | 18.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 18 | 0.069917 | 49.9 | 18.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (16 samples)
- Max 1-min load: 2.369140625; min available memory: 13717 MB; max container CPU: 399.57%; max container memory: 912.8MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

