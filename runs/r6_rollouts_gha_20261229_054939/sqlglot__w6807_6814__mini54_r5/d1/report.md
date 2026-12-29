# Round r6_rollouts_gha_20261229_054939/sqlglot__w6807_6814__mini54_r5/d1

Finished 2026-12-29T06:00:51Z; wall time 75 s; total API cost $0.0852 (per provider: {'mini54_r5': 0.085216}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r5 | sqlglot__w6807_6814 | 1 | Submitted | True | functional_fail | False | 0/6 | 0 | 17 | 0.0850611 | 44.8 | 38.38 | 6.29 | 0 | 19.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r5 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 17 | 0.085061 | 44.8 | 19.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (14 samples)
- Max 1-min load: 2.552734375; min available memory: 13674 MB; max container CPU: 399.96%; max container memory: 788.9MiB
- API retry log lines per condition: {'mini54_r5': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

