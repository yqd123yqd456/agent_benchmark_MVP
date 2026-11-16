# Round clean50a_gha_20261116_053527/sqlglot__pr8267__luna/d1

Finished 2026-11-16T05:41:51Z; wall time 75 s; total API cost $0.0022 (per provider: {'luna': 0.002228}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8267 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 11 | 0.0022097249999999996 | 27.8 | 24.13 | 3.61 | 0 | 22.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 11 | 0.00221 | 27.8 | 22.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (14 samples)
- Max 1-min load: 0.7158203125; min available memory: 14014 MB; max container CPU: 202.65%; max container memory: 571.8MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

