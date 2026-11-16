# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr6728__luna/d1

Finished 2026-11-16T04:53:29Z; wall time 118 s; total API cost $0.0052 (per provider: {'luna': 0.005206}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr6728 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 11 | 0.005187209999999999 | 65.5 | 56.97 | 8.41 | 0 | 34.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 11 | 0.005187 | 65.5 | 34.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (22 samples)
- Max 1-min load: 2.1416015625; min available memory: 13989 MB; max container CPU: 201.21%; max container memory: 895.9MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

