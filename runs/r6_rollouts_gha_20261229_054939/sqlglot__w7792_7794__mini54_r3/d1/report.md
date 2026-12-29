# Round r6_rollouts_gha_20261229_054939/sqlglot__w7792_7794__mini54_r3/d1

Finished 2026-12-29T05:59:18Z; wall time 97 s; total API cost $0.1718 (per provider: {'mini54_r3': 0.171807}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r3 | sqlglot__w7792_7794 | 1 | Submitted | True | fail_and_regression | False | 1/8 | 2 | 19 | 0.1716516 | 50.6 | 40.39 | 10.02 | 0 | 25.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r3 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 19 | 0.171652 | 50.6 | 25.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (18 samples)
- Max 1-min load: 2.58203125; min available memory: 13933 MB; max container CPU: 396.54%; max container memory: 1.114GiB
- API retry log lines per condition: {'mini54_r3': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

