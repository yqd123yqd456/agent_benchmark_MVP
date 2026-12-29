# Round r6_rollouts_gha_20261229_054939/sqlglot__w8667_8674__mini54_r6/d1

Finished 2026-12-29T06:02:57Z; wall time 95 s; total API cost $0.1418 (per provider: {'mini54_r6': 0.141783}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r6 | sqlglot__w8667_8674 | 1 | Submitted | True | fail_and_regression | False | 3/12 | 20 | 18 | 0.14162775000000002 | 47.6 | 39.66 | 7.87 | 0 | 25.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r6 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 18 | 0.141628 | 47.6 | 25.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (18 samples)
- Max 1-min load: 2.4453125; min available memory: 12769 MB; max container CPU: 399.69%; max container memory: 1.576GiB
- API retry log lines per condition: {'mini54_r6': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

