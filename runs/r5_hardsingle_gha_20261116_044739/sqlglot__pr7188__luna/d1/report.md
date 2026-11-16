# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr7188__luna/d1

Finished 2026-11-16T04:53:17Z; wall time 137 s; total API cost $0.0080 (per provider: {'luna': 0.007991}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7188 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 15 | 0.007972199999999999 | 95.6 | 84.6 | 10.94 | 0 | 24.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 15 | 0.007972 | 95.6 | 24.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (26 samples)
- Max 1-min load: 1.1533203125; min available memory: 13913 MB; max container CPU: 202.74%; max container memory: 694.5MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

