# Round clean50a_gha_20261116_053527/sqlglot__pr7136__haiku/d1

Finished 2026-11-16T05:40:46Z; wall time 117 s; total API cost $0.0133 (per provider: {'haiku': 0.013318}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr7136 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 13 | 0.01325093 | 73.4 | 62.06 | 11.32 | 0 | 23.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 13 | 0.013251 | 73.4 | 23.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (22 samples)
- Max 1-min load: 2.0078125; min available memory: 13933 MB; max container CPU: 203.09%; max container memory: 735.3MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

