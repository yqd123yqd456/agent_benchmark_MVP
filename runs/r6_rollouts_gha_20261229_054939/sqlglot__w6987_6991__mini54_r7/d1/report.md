# Round r6_rollouts_gha_20261229_054939/sqlglot__w6987_6991__mini54_r7/d1

Finished 2026-12-29T06:03:08Z; wall time 95 s; total API cost $0.1310 (per provider: {'mini54_r7': 0.131028}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | sqlglot__w6987_6991 | 1 | Submitted | True | functional_fail | False | 0/4 | 0 | 18 | 0.13087305000000002 | 60.7 | 53.32 | 7.24 | 0 | 18.5 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 18 | 0.130873 | 60.7 | 18.5 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (18 samples)
- Max 1-min load: 2.0703125; min available memory: 13491 MB; max container CPU: 397.63%; max container memory: 987.2MiB
- API retry log lines per condition: {'mini54_r7': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

