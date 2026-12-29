# Round r6_rollouts_gha_20261229_054939/sqlglot__w8778_8788__mini54_r4/d1

Finished 2026-12-29T06:11:01Z; wall time 275 s; total API cost $0.1295 (per provider: {'mini54_r4': 0.129453}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | sqlglot__w8778_8788 | 1 | Submitted | True | functional_fail | False | 0/13 | 0 | 21 | 0.12929744999999998 | 55.4 | 41.63 | 13.6 | 0 | 201.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 21 | 0.129297 | 55.4 | 201.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (54 samples)
- Max 1-min load: 3.85302734375; min available memory: 8700 MB; max container CPU: 398.71%; max container memory: 6GiB
- API retry log lines per condition: {'mini54_r4': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

