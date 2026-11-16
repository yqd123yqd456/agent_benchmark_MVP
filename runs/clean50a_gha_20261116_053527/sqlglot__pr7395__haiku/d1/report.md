# Round clean50a_gha_20261116_053527/sqlglot__pr7395__haiku/d1

Finished 2026-11-16T05:41:14Z; wall time 55 s; total API cost $0.0021 (per provider: {'haiku': 0.002106}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr7395 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 5 | 0.0020386049999999998 | 13.7 | 9.39 | 4.32 | 0 | 24.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 5 | 0.002039 | 13.7 | 24.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (10 samples)
- Max 1-min load: 1.341796875; min available memory: 13433 MB; max container CPU: 210.19%; max container memory: 1.021GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

