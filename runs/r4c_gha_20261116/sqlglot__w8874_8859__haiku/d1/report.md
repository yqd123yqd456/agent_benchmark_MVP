# Round r4c_gha_20261116/sqlglot__w8874_8859__haiku/d1

Finished 2026-11-16T03:58:36Z; wall time 267 s; total API cost $0.0278 (per provider: {'haiku': 0.027815}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__w8874_8859 | 1 | Submitted | True | resolved | True | 5/5 | 0 | 34 | 0.027748115000000004 | 223.9 | 97.44 | 126.22 | 0 | 26.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 34 | 0.027748 | 223.9 | 26.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (52 samples)
- Max 1-min load: 3.0849609375; min available memory: 12551 MB; max container CPU: 396.83%; max container memory: 1.919GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

