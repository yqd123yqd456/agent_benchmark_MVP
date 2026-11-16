# Round clean50b_gha_20261116_055636/sqlglot__pr7686__haiku/d1

Finished 2026-11-16T06:03:16Z; wall time 86 s; total API cost $0.0036 (per provider: {'haiku': 0.003556}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr7686 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 8 | 0.0034888099999999997 | 40.6 | 17.98 | 22.62 | 0 | 22.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 8 | 0.003489 | 40.6 | 22.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (16 samples)
- Max 1-min load: 1.705078125; min available memory: 14074 MB; max container CPU: 204.18%; max container memory: 649.8MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

