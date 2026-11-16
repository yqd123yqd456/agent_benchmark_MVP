# Round clean50a_gha_20261116_053527/sqlglot__pr8733__haiku/d1

Finished 2026-11-16T05:54:53Z; wall time 176 s; total API cost $0.0124 (per provider: {'haiku': 0.012408}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8733 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 15 | 0.012340854999999998 | 121.7 | 52.77 | 68.81 | 0 | 34.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 15 | 0.012341 | 121.7 | 34.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (34 samples)
- Max 1-min load: 0.74658203125; min available memory: 12906 MB; max container CPU: 204.16%; max container memory: 1.646GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

