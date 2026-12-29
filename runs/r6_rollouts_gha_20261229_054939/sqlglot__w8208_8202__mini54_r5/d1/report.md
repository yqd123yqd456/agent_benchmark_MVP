# Round r6_rollouts_gha_20261229_054939/sqlglot__w8208_8202__mini54_r5/d1

Finished 2026-12-29T06:01:33Z; wall time 95 s; total API cost $0.1263 (per provider: {'mini54_r5': 0.126349}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r5 | sqlglot__w8208_8202 | 1 | Submitted | True | fail_and_regression | False | 0/5 | 1 | 21 | 0.12619394999999997 | 66.2 | 50.46 | 15.59 | 0 | 18.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r5 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 21 | 0.126194 | 66.2 | 18.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (18 samples)
- Max 1-min load: 1.87060546875; min available memory: 12996 MB; max container CPU: 397.68%; max container memory: 1.51GiB
- API retry log lines per condition: {'mini54_r5': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

