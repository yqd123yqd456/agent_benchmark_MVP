# Round r4c_gha_20261116/sqlglot__w8208_8202__haiku/d1

Finished 2026-11-16T04:10:09Z; wall time 316 s; total API cost $0.0345 (per provider: {'haiku': 0.034469}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__w8208_8202 | 1 | Submitted | True | resolved | True | 5/5 | 0 | 29 | 0.03440248 | 269.0 | 153.05 | 115.65 | 0 | 28.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 29 | 0.034402 | 269.0 | 28.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (62 samples)
- Max 1-min load: 3.0341796875; min available memory: 13854 MB; max container CPU: 397.11%; max container memory: 943.1MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

