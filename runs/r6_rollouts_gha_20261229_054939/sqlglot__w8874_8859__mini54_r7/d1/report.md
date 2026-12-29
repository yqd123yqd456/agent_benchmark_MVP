# Round r6_rollouts_gha_20261229_054939/sqlglot__w8874_8859__mini54_r7/d1

Finished 2026-12-29T06:11:40Z; wall time 137 s; total API cost $0.1252 (per provider: {'mini54_r7': 0.125172}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | sqlglot__w8874_8859 | 1 | Submitted | True | fail_and_regression | False | 2/5 | 6 | 25 | 0.12501629999999997 | 67.4 | 52.17 | 14.95 | 0 | 43.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 25 | 0.125016 | 67.4 | 43.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (26 samples)
- Max 1-min load: 4.29443359375; min available memory: 12651 MB; max container CPU: 396.22%; max container memory: 2.192GiB
- API retry log lines per condition: {'mini54_r7': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

