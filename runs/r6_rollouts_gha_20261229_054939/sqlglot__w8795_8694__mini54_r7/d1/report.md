# Round r6_rollouts_gha_20261229_054939/sqlglot__w8795_8694__mini54_r7/d1

Finished 2026-12-29T06:07:05Z; wall time 135 s; total API cost $0.2209 (per provider: {'mini54_r7': 0.220933}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | sqlglot__w8795_8694 | 1 | Submitted | True | fail_and_regression | False | 1/7 | 1 | 44 | 0.22077765000000008 | 88.2 | 73.21 | 14.65 | 0 | 26.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 44 | 0.220778 | 88.2 | 26.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (26 samples)
- Max 1-min load: 2.28662109375; min available memory: 12680 MB; max container CPU: 397.56%; max container memory: 1.906GiB
- API retry log lines per condition: {'mini54_r7': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

