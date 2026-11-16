# Round dev20_gha_20261116/sqlglot__pr7649__luna/d1

Finished 2026-11-16T01:49:14Z; wall time 175 s; total API cost $0.0099 (per provider: {'luna': 0.009889}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7649 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 20 | 0.0098651 | 131.6 | 121.25 | 10.23 | 0 | 23.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 0 | 0 | 20 | 0.009865 | 131.6 | 23.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (34 samples)
- Max 1-min load: 0.701171875; min available memory: 13924 MB; max container CPU: 202.1%; max container memory: 701.3MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

