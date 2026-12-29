# Round r6_rollouts_gha_20261229_054939/sqlglot__w8778_8788__mini54_r5/d1

Finished 2026-12-29T06:21:39Z; wall time 636 s; total API cost $0.1117 (per provider: {'mini54_r5': 0.111724}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r5 | sqlglot__w8778_8788 | 1 | Submitted | True | fail_and_regression | False | 0/13 | 4 | 24 | 0.11156835000000001 | 422.2 | 48.0 | 374.03 | 2 | 190.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r5 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 24 | 0.111568 | 422.2 | 190.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (126 samples)
- Max 1-min load: 4.57080078125; min available memory: 8696 MB; max container CPU: 399.04%; max container memory: 6GiB
- API retry log lines per condition: {'mini54_r5': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

