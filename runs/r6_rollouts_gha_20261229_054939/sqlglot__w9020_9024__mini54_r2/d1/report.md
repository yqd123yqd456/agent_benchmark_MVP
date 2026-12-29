# Round r6_rollouts_gha_20261229_054939/sqlglot__w9020_9024__mini54_r2/d1

Finished 2026-12-29T06:11:35Z; wall time 114 s; total API cost $0.1344 (per provider: {'mini54_r2': 0.134378}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r2 | sqlglot__w9020_9024 | 1 | Submitted | True | fail_and_regression | False | 0/7 | 23 | 18 | 0.13422270000000003 | 67.4 | 58.18 | 9.14 | 0 | 32.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r2 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 18 | 0.134223 | 67.4 | 32.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (22 samples)
- Max 1-min load: 2.958984375; min available memory: 12617 MB; max container CPU: 398.81%; max container memory: 1.913GiB
- API retry log lines per condition: {'mini54_r2': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

