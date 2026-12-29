# Round r6_rollouts_gha_20261229_054939/sqlglot__w6650_6671__mini54_r2/d1

Finished 2026-12-29T05:56:42Z; wall time 65 s; total API cost $0.0989 (per provider: {'mini54_r2': 0.098942}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r2 | sqlglot__w6650_6671 | 1 | Submitted | True | fail_and_regression | False | 0/4 | 3 | 14 | 0.09878700000000001 | 37.2 | 31.6 | 5.53 | 0 | 18.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r2 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 14 | 0.098787 | 37.2 | 18.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (12 samples)
- Max 1-min load: 4.37451171875; min available memory: 13549 MB; max container CPU: 392.53%; max container memory: 1.241GiB
- API retry log lines per condition: {'mini54_r2': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

