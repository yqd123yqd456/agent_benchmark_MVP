# Round clean50a_gha_20261116_053527/sqlglot__pr6884__luna/d1

Finished 2026-11-16T05:43:12Z; wall time 106 s; total API cost $0.0053 (per provider: {'luna': 0.005287}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr6884 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 13 | 0.005268550000000002 | 47.1 | 38.9 | 8.07 | 0 | 32.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 13 | 0.005269 | 47.1 | 32.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (20 samples)
- Max 1-min load: 1.4951171875; min available memory: 14240 MB; max container CPU: 204.59%; max container memory: 662.3MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

