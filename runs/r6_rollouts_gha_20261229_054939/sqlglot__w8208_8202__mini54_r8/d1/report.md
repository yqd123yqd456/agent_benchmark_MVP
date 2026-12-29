# Round r6_rollouts_gha_20261229_054939/sqlglot__w8208_8202__mini54_r8/d1

Finished 2026-12-29T06:06:36Z; wall time 115 s; total API cost $0.1686 (per provider: {'mini54_r8': 0.168614}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r8 | sqlglot__w8208_8202 | 1 | Submitted | True | fail_and_regression | False | 3/5 | 4 | 26 | 0.16845870000000002 | 78.0 | 51.7 | 26.1 | 0 | 18.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r8 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 26 | 0.168459 | 78.0 | 18.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (22 samples)
- Max 1-min load: 2.02490234375; min available memory: 13014 MB; max container CPU: 399.43%; max container memory: 1.488GiB
- API retry log lines per condition: {'mini54_r8': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

