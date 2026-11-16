# Round dev20_gha_20261116/sqlglot__pr8596__luna/d1

Finished 2026-11-16T01:43:29Z; wall time 137 s; total API cost $0.0078 (per provider: {'luna': 0.007842}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8596 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 12 | 0.007823395 | 84.1 | 78.63 | 5.42 | 0 | 30.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 12 | 0.007823 | 84.1 | 30.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (26 samples)
- Max 1-min load: 1.97119140625; min available memory: 13545 MB; max container CPU: 202.63%; max container memory: 1.024GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

