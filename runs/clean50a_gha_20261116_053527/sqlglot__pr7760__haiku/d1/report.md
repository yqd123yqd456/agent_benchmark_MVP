# Round clean50a_gha_20261116_053527/sqlglot__pr7760__haiku/d1

Finished 2026-11-16T05:43:10Z; wall time 137 s; total API cost $0.0027 (per provider: {'haiku': 0.002742}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr7760 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 6 | 0.0026750449999999996 | 84.8 | 14.12 | 70.67 | 0 | 33.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 6 | 0.002675 | 84.8 | 33.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (26 samples)
- Max 1-min load: 2.26904296875; min available memory: 12921 MB; max container CPU: 204.36%; max container memory: 1.649GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

