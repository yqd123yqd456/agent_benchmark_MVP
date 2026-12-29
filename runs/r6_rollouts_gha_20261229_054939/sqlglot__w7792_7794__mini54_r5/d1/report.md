# Round r6_rollouts_gha_20261229_054939/sqlglot__w7792_7794__mini54_r5/d1

Finished 2026-12-29T06:02:57Z; wall time 127 s; total API cost $0.1603 (per provider: {'mini54_r5': 0.160275}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r5 | sqlglot__w7792_7794 | 1 | Submitted | True | fail_and_regression | False | 1/8 | 2 | 26 | 0.16011974999999998 | 79.7 | 67.19 | 12.26 | 0 | 24.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r5 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 26 | 0.16012 | 79.7 | 24.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (24 samples)
- Max 1-min load: 2.16845703125; min available memory: 13985 MB; max container CPU: 394.78%; max container memory: 931.4MiB
- API retry log lines per condition: {'mini54_r5': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

