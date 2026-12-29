# Round r6_rollouts_gha_20261229_054939/sqlglot__w8778_8788__mini54_r3/d1

Finished 2026-12-29T06:06:24Z; wall time 126 s; total API cost $0.1872 (per provider: {'mini54_r3': 0.187187}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r3 | sqlglot__w8778_8788 | 1 | Submitted | True | fail_and_regression | False | 2/13 | 1 | 24 | 0.1870314 | 67.9 | 57.92 | 9.72 | 0 | 34.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r3 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 24 | 0.187031 | 67.9 | 34.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (24 samples)
- Max 1-min load: 3.39404296875; min available memory: 12565 MB; max container CPU: 398.5%; max container memory: 2.143GiB
- API retry log lines per condition: {'mini54_r3': 1}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

