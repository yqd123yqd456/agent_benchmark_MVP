# Round r6_rollouts_gha_20261229_054939/sqlglot__w8778_8788__mini54_r8/d1

Finished 2026-12-29T06:36:53Z; wall time 256 s; total API cost $0.1071 (per provider: {'mini54_r8': 0.107059}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r8 | sqlglot__w8778_8788 | 1 | Submitted | True | functional_fail | False | 1/13 | 0 | 23 | 0.10690364999999999 | 56.9 | 46.79 | 9.96 | 0 | 170.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r8 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 23 | 0.106904 | 56.9 | 170.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (50 samples)
- Max 1-min load: 3.33544921875; min available memory: 8690 MB; max container CPU: 397.6%; max container memory: 6GiB
- API retry log lines per condition: {'mini54_r8': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

