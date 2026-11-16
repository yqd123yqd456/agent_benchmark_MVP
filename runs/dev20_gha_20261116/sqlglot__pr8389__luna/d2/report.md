# Round dev20_gha_20261116/sqlglot__pr8389__luna/d2

Finished 2026-11-16T02:17:17Z; wall time 217 s; total API cost $0.0103 (per provider: {'luna': 0.010293}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8389 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 21 | 0.01027469 | 168.9 | 130.64 | 38.19 | 0 | 23.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 21 | 0.010275 | 168.9 | 23.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (42 samples)
- Max 1-min load: 1.505859375; min available memory: 13797 MB; max container CPU: 208.64%; max container memory: 681.3MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

