# Round r6_rollouts_gha_20261229_054939/sqlglot__w8778_8788__mini54_r7/d1

Finished 2026-12-29T06:32:36Z; wall time 157 s; total API cost $0.2103 (per provider: {'mini54_r7': 0.210259}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | sqlglot__w8778_8788 | 1 | Submitted | True | fail_and_regression | False | 3/13 | 1 | 42 | 0.21010364999999995 | 105.5 | 75.09 | 30.01 | 0 | 35.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 42 | 0.210104 | 105.5 | 35.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (30 samples)
- Max 1-min load: 2.89501953125; min available memory: 13024 MB; max container CPU: 396.78%; max container memory: 1.746GiB
- API retry log lines per condition: {'mini54_r7': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

