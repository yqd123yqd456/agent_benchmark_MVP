# Round dev20_gha_20261116/sqlglot__pr6876__luna/d1

Finished 2026-11-16T01:43:30Z; wall time 138 s; total API cost $0.0072 (per provider: {'luna': 0.007233}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr6876 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 15 | 0.0072095399999999995 | 87.4 | 81.33 | 6.01 | 0 | 24.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 15 | 0.00721 | 87.4 | 24.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (26 samples)
- Max 1-min load: 1.01708984375; min available memory: 13998 MB; max container CPU: 210.73%; max container memory: 669.8MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

