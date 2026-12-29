# Round r6_rollouts_gha_20261229_054939/sqlglot__w6807_6814__mini54_r2/d1

Finished 2026-12-29T05:56:23Z; wall time 85 s; total API cost $0.1188 (per provider: {'mini54_r2': 0.118752}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r2 | sqlglot__w6807_6814 | 1 | Submitted | True | fail_and_regression | False | 0/6 | 31 | 14 | 0.11859644999999999 | 38.9 | 33.62 | 5.15 | 0 | 22.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r2 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 14 | 0.118596 | 38.9 | 22.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (16 samples)
- Max 1-min load: 1.79345703125; min available memory: 13826 MB; max container CPU: 398.24%; max container memory: 810.1MiB
- API retry log lines per condition: {'mini54_r2': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

