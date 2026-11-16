# Round clean50b_gha_20261116_055636/sqlglot__pr7791__haiku/d1

Finished 2026-11-16T06:03:58Z; wall time 105 s; total API cost $0.0041 (per provider: {'haiku': 0.004097}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr7791 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 10 | 0.00402985 | 58.1 | 23.76 | 34.3 | 0 | 21.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 10 | 0.00403 | 58.1 | 21.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (20 samples)
- Max 1-min load: 1.201171875; min available memory: 14083 MB; max container CPU: 210.44%; max container memory: 642.1MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

