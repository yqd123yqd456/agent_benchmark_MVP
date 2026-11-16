# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr7457__luna/d1

Finished 2026-11-16T04:53:16Z; wall time 137 s; total API cost $0.0083 (per provider: {'luna': 0.008303}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7457 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 17 | 0.00828491 | 94.9 | 87.49 | 7.28 | 0 | 24.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 17 | 0.008285 | 94.9 | 24.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (26 samples)
- Max 1-min load: 1.48779296875; min available memory: 13474 MB; max container CPU: 202.88%; max container memory: 1021MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

