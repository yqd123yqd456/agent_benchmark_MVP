# Round r6_rollouts_gha_20261229_054939/sqlglot__w8667_8674__mini54_r7/d1

Finished 2026-12-29T06:04:13Z; wall time 75 s; total API cost $0.1285 (per provider: {'mini54_r7': 0.128497}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | sqlglot__w8667_8674 | 1 | Submitted | True | fail_and_regression | False | 1/12 | 11 | 14 | 0.12834210000000001 | 37.0 | 29.6 | 7.26 | 0 | 28.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 14 | 0.128342 | 37.0 | 28.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (14 samples)
- Max 1-min load: 3.5244140625; min available memory: 12596 MB; max container CPU: 398.1%; max container memory: 1.767GiB
- API retry log lines per condition: {'mini54_r7': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

