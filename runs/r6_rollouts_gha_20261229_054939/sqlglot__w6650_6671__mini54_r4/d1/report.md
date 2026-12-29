# Round r6_rollouts_gha_20261229_054939/sqlglot__w6650_6671__mini54_r4/d1

Finished 2026-12-29T06:00:16Z; wall time 105 s; total API cost $0.1821 (per provider: {'mini54_r4': 0.182114}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | sqlglot__w6650_6671 | 1 | Submitted | True | fail_and_regression | False | 1/4 | 4 | 34 | 0.18195915000000001 | 68.6 | 58.92 | 9.46 | 0 | 18.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 34 | 0.181959 | 68.6 | 18.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (20 samples)
- Max 1-min load: 1.82666015625; min available memory: 13949 MB; max container CPU: 398.77%; max container memory: 951.2MiB
- API retry log lines per condition: {'mini54_r4': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

