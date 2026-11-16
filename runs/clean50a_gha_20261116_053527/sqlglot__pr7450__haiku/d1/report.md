# Round clean50a_gha_20261116_053527/sqlglot__pr7450__haiku/d1

Finished 2026-11-16T05:40:05Z; wall time 77 s; total API cost $0.0046 (per provider: {'haiku': 0.004599}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr7450 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 11 | 0.004531609999999999 | 27.3 | 21.62 | 5.63 | 0 | 21.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 11 | 0.004532 | 27.3 | 21.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (14 samples)
- Max 1-min load: 1.51806640625; min available memory: 14001 MB; max container CPU: 200.9%; max container memory: 551.5MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

