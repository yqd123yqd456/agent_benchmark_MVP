# Round dev20_gha_20261116/sqlglot__pr8825__luna/d1

Finished 2026-11-16T01:51:26Z; wall time 96 s; total API cost $0.0026 (per provider: {'luna': 0.002587}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8825 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 9 | 0.00256167 | 44.3 | 37.39 | 6.82 | 0 | 36.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 9 | 0.002562 | 44.3 | 36.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (18 samples)
- Max 1-min load: 1.18359375; min available memory: 13235 MB; max container CPU: 202.26%; max container memory: 1.306GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

