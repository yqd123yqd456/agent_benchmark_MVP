# Round r6_rollouts_gha_20261229_054939/sqlglot__w9020_9024__mini54_r6/d1

Finished 2026-12-29T06:18:41Z; wall time 105 s; total API cost $0.1244 (per provider: {'mini54_r6': 0.124357}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r6 | sqlglot__w9020_9024 | 1 | Submitted | True | fail_and_regression | False | 0/7 | 3 | 30 | 0.12420209999999998 | 65.3 | 51.72 | 13.4 | 0 | 28.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r6 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 30 | 0.124202 | 65.3 | 28.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (20 samples)
- Max 1-min load: 2.9150390625; min available memory: 12374 MB; max container CPU: 398.08%; max container memory: 1.904GiB
- API retry log lines per condition: {'mini54_r6': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

