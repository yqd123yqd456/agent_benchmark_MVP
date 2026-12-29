# Round r6_rollouts_gha_20261229_054939/sqlglot__w7108_7115__mini54_r8/d1

Finished 2026-12-29T06:09:14Z; wall time 116 s; total API cost $0.1278 (per provider: {'mini54_r8': 0.127793}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r8 | sqlglot__w7108_7115 | 1 | Submitted | True | fail_and_regression | False | 2/8 | 2 | 28 | 0.12763814999999998 | 69.8 | 53.42 | 16.15 | 0 | 25.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r8 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 28 | 0.127638 | 69.8 | 25.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (22 samples)
- Max 1-min load: 2.89208984375; min available memory: 13947 MB; max container CPU: 397.6%; max container memory: 821.8MiB
- API retry log lines per condition: {'mini54_r8': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

