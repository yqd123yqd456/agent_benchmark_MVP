# Round r6_rollouts_gha_20261229_054939/sqlglot__w6728_6679__mini54_r7/d1

Finished 2026-12-29T06:07:42Z; wall time 126 s; total API cost $0.1597 (per provider: {'mini54_r7': 0.159728}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | sqlglot__w6728_6679 | 1 | Submitted | True | functional_fail | False | 0/5 | 0 | 27 | 0.15957269999999998 | 78.6 | 64.22 | 14.15 | 0 | 28.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 27 | 0.159573 | 78.6 | 28.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (24 samples)
- Max 1-min load: 2.6455078125; min available memory: 13930 MB; max container CPU: 396.84%; max container memory: 912.8MiB
- API retry log lines per condition: {'mini54_r7': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

