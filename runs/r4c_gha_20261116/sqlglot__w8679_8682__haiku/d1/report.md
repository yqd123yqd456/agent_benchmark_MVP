# Round r4c_gha_20261116/sqlglot__w8679_8682__haiku/d1

Finished 2026-11-16T03:54:29Z; wall time 407 s; total API cost $0.1536 (per provider: {'haiku': 0.153576}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__w8679_8682 | 1 | Submitted | True | resolved | True | 8/8 | 0 | 51 | 0.153509305 | 348.9 | 222.56 | 125.81 | 0 | 39.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 51 | 0.153509 | 348.9 | 39.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (80 samples)
- Max 1-min load: 3.92529296875; min available memory: 12860 MB; max container CPU: 396.09%; max container memory: 1.991GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

