# Round r6_rollouts_gha_20261229_054939/sqlglot__w6768_6761__mini54_r2/d1

Finished 2026-12-29T06:00:05Z; wall time 167 s; total API cost $0.2752 (per provider: {'mini54_r2': 0.275159}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r2 | sqlglot__w6768_6761 | 1 | Submitted | True | fail_and_regression | False | 0/4 | 1 | 36 | 0.27500399999999997 | 111.0 | 81.17 | 29.44 | 0 | 34.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r2 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 36 | 0.275004 | 111.0 | 34.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (32 samples)
- Max 1-min load: 2.8603515625; min available memory: 13895 MB; max container CPU: 396.34%; max container memory: 1.086GiB
- API retry log lines per condition: {'mini54_r2': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

