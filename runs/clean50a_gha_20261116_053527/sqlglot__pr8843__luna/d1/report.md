# Round clean50a_gha_20261116_053527/sqlglot__pr8843__luna/d1

Finished 2026-11-16T05:43:47Z; wall time 195 s; total API cost $0.0145 (per provider: {'luna': 0.014532}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8843 | 1 | Submitted | True | functional_fail | False | 1/2 | 0 | 20 | 0.01451369 | 141.8 | 132.07 | 9.61 | 0 | 34.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 0 | 0 | 20 | 0.014514 | 141.8 | 34.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (38 samples)
- Max 1-min load: 1.5673828125; min available memory: 13382 MB; max container CPU: 207.84%; max container memory: 1.205GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

