# Round r6_rollouts_gha_20261229_054939/sqlglot__w8667_8674__mini54_r1/d1

Finished 2026-12-29T05:55:06Z; wall time 76 s; total API cost $0.1223 (per provider: {'mini54_r1': 0.122264}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r1 | sqlglot__w8667_8674 | 1 | Submitted | True | fail_and_regression | False | 1/12 | 2 | 18 | 0.12210855000000001 | 35.6 | 30.56 | 4.96 | 0 | 26.5 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r1 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 18 | 0.122109 | 35.6 | 26.5 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (14 samples)
- Max 1-min load: 3.93017578125; min available memory: 12637 MB; max container CPU: 397.59%; max container memory: 1.738GiB
- API retry log lines per condition: {'mini54_r1': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

