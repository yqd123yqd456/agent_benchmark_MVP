# Round clean50b_gha_20261116_055636/sqlglot__pr8219__luna/d1

Finished 2026-11-16T06:02:55Z; wall time 198 s; total API cost $0.0088 (per provider: {'luna': 0.00875}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8219 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 16 | 0.008731755 | 147.4 | 71.85 | 75.41 | 0 | 21.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 16 | 0.008732 | 147.4 | 21.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (38 samples)
- Max 1-min load: 2.16455078125; min available memory: 13801 MB; max container CPU: 200.9%; max container memory: 666.4MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

