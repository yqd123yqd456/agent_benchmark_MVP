# Round clean50b_gha_20261116_055636/sqlglot__pr7281__haiku/d1

Finished 2026-11-16T06:02:29Z; wall time 176 s; total API cost $0.0098 (per provider: {'haiku': 0.009783}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr7281 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 12 | 0.00971625 | 131.8 | 46.76 | 84.98 | 0 | 24.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 12 | 0.009716 | 131.8 | 24.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (34 samples)
- Max 1-min load: 1.3115234375; min available memory: 13523 MB; max container CPU: 209.09%; max container memory: 1.012GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

