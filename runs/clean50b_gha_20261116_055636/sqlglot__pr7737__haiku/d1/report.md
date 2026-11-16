# Round clean50b_gha_20261116_055636/sqlglot__pr7737__haiku/d1

Finished 2026-11-16T06:01:45Z; wall time 127 s; total API cost $0.0041 (per provider: {'haiku': 0.004066}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr7737 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 8 | 0.003998529999999999 | 81.3 | 20.44 | 60.86 | 0 | 21.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 8 | 0.003999 | 81.3 | 21.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (24 samples)
- Max 1-min load: 0.7900390625; min available memory: 13617 MB; max container CPU: 209.85%; max container memory: 744.5MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

