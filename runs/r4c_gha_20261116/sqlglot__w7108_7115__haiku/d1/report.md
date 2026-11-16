# Round r4c_gha_20261116/sqlglot__w7108_7115__haiku/d1

Finished 2026-11-16T03:52:24Z; wall time 164 s; total API cost $0.0158 (per provider: {'haiku': 0.015798}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__w7108_7115 | 1 | Submitted | True | resolved | True | 8/8 | 0 | 19 | 0.015730895 | 134.1 | 74.77 | 59.28 | 0 | 18.5 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 19 | 0.015731 | 134.1 | 18.5 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (32 samples)
- Max 1-min load: 2.10009765625; min available memory: 13191 MB; max container CPU: 398.63%; max container memory: 1.336GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

