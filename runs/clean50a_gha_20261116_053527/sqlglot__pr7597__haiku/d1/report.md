# Round clean50a_gha_20261116_053527/sqlglot__pr7597__haiku/d1

Finished 2026-11-16T05:45:02Z; wall time 115 s; total API cost $0.0046 (per provider: {'haiku': 0.004647}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr7597 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 13 | 0.004580165 | 72.1 | 25.05 | 47.02 | 0 | 21.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 13 | 0.00458 | 72.1 | 21.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (22 samples)
- Max 1-min load: 0.96728515625; min available memory: 12608 MB; max container CPU: 205.62%; max container memory: 1.647GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

