# Round r6_rollouts_gha_20261229_054939/sqlglot__w9020_9024__mini54_r1/d1

Finished 2026-12-29T06:09:39Z; wall time 946 s; total API cost $0.0834 (per provider: {'mini54_r1': 0.083387}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r1 | sqlglot__w9020_9024 | 1 | Submitted | True | eval_timeout | False | 0/7 |  | 16 | 0.08323140000000001 | 36.5 | 30.71 | 5.7 | 0 | 900.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r1 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 16 | 0.083231 | 36.5 | 900.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (188 samples)
- Max 1-min load: 3.27587890625; min available memory: 7975 MB; max container CPU: 398.7%; max container memory: 6GiB
- API retry log lines per condition: {'mini54_r1': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

