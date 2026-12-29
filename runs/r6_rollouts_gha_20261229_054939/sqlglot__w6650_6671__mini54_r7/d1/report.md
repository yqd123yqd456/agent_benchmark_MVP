# Round r6_rollouts_gha_20261229_054939/sqlglot__w6650_6671__mini54_r7/d1

Finished 2026-12-29T06:05:37Z; wall time 86 s; total API cost $0.1007 (per provider: {'mini54_r7': 0.100704}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | sqlglot__w6650_6671 | 1 | Submitted | True | fail_and_regression | False | 1/4 | 4 | 21 | 0.10054890000000001 | 53.7 | 46.78 | 6.74 | 0 | 17.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 21 | 0.100549 | 53.7 | 17.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (16 samples)
- Max 1-min load: 1.85107421875; min available memory: 13949 MB; max container CPU: 397.39%; max container memory: 868MiB
- API retry log lines per condition: {'mini54_r7': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

