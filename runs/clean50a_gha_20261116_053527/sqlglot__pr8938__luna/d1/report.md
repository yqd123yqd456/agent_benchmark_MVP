# Round clean50a_gha_20261116_053527/sqlglot__pr8938__luna/d1

Finished 2026-11-16T05:40:42Z; wall time 106 s; total API cost $0.0059 (per provider: {'luna': 0.005873}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8938 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 14 | 0.00585489 | 47.8 | 41.04 | 6.63 | 0 | 37.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 14 | 0.005855 | 47.8 | 37.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (20 samples)
- Max 1-min load: 0.75244140625; min available memory: 13452 MB; max container CPU: 202.88%; max container memory: 1.071GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

