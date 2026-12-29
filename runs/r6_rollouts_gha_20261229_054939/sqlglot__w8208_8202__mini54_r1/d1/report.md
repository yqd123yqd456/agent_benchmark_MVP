# Round r6_rollouts_gha_20261229_054939/sqlglot__w8208_8202__mini54_r1/d1

Finished 2026-12-29T05:55:24Z; wall time 98 s; total API cost $0.1680 (per provider: {'mini54_r1': 0.16799}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r1 | sqlglot__w8208_8202 | 1 | Submitted | True | fail_and_regression | False | 0/5 | 2 | 22 | 0.16783485 | 60.0 | 45.08 | 14.77 | 0 | 18.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r1 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 22 | 0.167835 | 60.0 | 18.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (18 samples)
- Max 1-min load: 2.0341796875; min available memory: 13522 MB; max container CPU: 399.14%; max container memory: 1.07GiB
- API retry log lines per condition: {'mini54_r1': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

