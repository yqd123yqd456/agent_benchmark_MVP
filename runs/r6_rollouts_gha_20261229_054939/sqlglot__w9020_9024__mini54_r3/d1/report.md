# Round r6_rollouts_gha_20261229_054939/sqlglot__w9020_9024__mini54_r3/d1

Finished 2026-12-29T06:13:11Z; wall time 95 s; total API cost $0.0894 (per provider: {'mini54_r3': 0.08941}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r3 | sqlglot__w9020_9024 | 1 | Submitted | True | fail_and_regression | False | 0/7 | 6 | 18 | 0.08925495 | 54.3 | 45.79 | 8.36 | 0 | 27.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r3 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 18 | 0.089255 | 54.3 | 27.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (18 samples)
- Max 1-min load: 3.18212890625; min available memory: 12322 MB; max container CPU: 397.48%; max container memory: 2.229GiB
- API retry log lines per condition: {'mini54_r3': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

