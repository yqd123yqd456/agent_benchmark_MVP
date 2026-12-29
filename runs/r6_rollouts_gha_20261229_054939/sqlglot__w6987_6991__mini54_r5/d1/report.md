# Round r6_rollouts_gha_20261229_054939/sqlglot__w6987_6991__mini54_r5/d1

Finished 2026-12-29T06:00:13Z; wall time 65 s; total API cost $0.0588 (per provider: {'mini54_r5': 0.058793}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r5 | sqlglot__w6987_6991 | 1 | Submitted | True | functional_fail | False | 1/4 | 0 | 16 | 0.058637550000000004 | 31.2 | 25.84 | 5.25 | 0 | 19.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r5 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 16 | 0.058638 | 31.2 | 19.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (12 samples)
- Max 1-min load: 1.94873046875; min available memory: 13334 MB; max container CPU: 399.54%; max container memory: 1.012GiB
- API retry log lines per condition: {'mini54_r5': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

