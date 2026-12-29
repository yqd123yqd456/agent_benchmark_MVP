# Round r6_rollouts_gha_20261229_054939/sqlglot__w6650_6671__mini54_r1/d1

Finished 2026-12-29T05:55:35Z; wall time 107 s; total API cost $0.1141 (per provider: {'mini54_r1': 0.114058}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r1 | sqlglot__w6650_6671 | 1 | Submitted | True | fail_and_regression | False | 0/4 | 642 | 22 | 0.11390235000000001 | 52.2 | 45.37 | 6.74 | 0 | 30.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r1 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 22 | 0.113902 | 52.2 | 30.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (20 samples)
- Max 1-min load: 5.4306640625; min available memory: 13894 MB; max container CPU: 397.22%; max container memory: 1015MiB
- API retry log lines per condition: {'mini54_r1': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

