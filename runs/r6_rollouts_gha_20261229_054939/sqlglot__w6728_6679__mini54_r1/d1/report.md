# Round r6_rollouts_gha_20261229_054939/sqlglot__w6728_6679__mini54_r1/d1

Finished 2026-12-29T05:55:56Z; wall time 107 s; total API cost $0.1263 (per provider: {'mini54_r1': 0.126313}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r1 | sqlglot__w6728_6679 | 1 | Submitted | True | fail_and_regression | False | 1/5 | 2 | 27 | 0.12615795 | 52.8 | 41.1 | 11.5 | 0 | 30.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r1 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 27 | 0.126158 | 52.8 | 30.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (20 samples)
- Max 1-min load: 2.7373046875; min available memory: 13871 MB; max container CPU: 399.2%; max container memory: 1.027GiB
- API retry log lines per condition: {'mini54_r1': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

