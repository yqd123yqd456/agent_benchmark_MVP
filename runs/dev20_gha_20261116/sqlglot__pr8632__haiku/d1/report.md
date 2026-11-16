# Round dev20_gha_20261116/sqlglot__pr8632__haiku/d1

Finished 2026-11-16T01:55:00Z; wall time 126 s; total API cost $0.0043 (per provider: {'haiku': 0.004254}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8632 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 7 | 0.004186925 | 63.3 | 19.08 | 44.21 | 0 | 45.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 7 | 0.004187 | 63.3 | 45.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (24 samples)
- Max 1-min load: 2.4228515625; min available memory: 13720 MB; max container CPU: 205.11%; max container memory: 1.144GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

