# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr7187__luna/d1

Finished 2026-11-16T04:54:59Z; wall time 145 s; total API cost $0.0097 (per provider: {'luna': 0.00965}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7187 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 13 | 0.009625664999999999 | 103.4 | 92.71 | 10.57 | 0 | 23.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 13 | 0.009626 | 103.4 | 23.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (28 samples)
- Max 1-min load: 1.32763671875; min available memory: 13827 MB; max container CPU: 206.9%; max container memory: 689.3MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

