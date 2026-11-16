# Round r4c_gha_20261116/sqlglot__w8778_8788__haiku/d1

Finished 2026-11-16T03:55:06Z; wall time 466 s; total API cost $0.0389 (per provider: {'haiku': 0.038876}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__w8778_8788 | 1 | Submitted | True | resolved | True | 13/13 | 0 | 46 | 0.038808845 | 425.2 | 146.08 | 278.83 | 0 | 26.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 46 | 0.038809 | 425.2 | 26.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (92 samples)
- Max 1-min load: 3.64794921875; min available memory: 12619 MB; max container CPU: 397.24%; max container memory: 1.808GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

