# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8202__haiku/d1

Finished 2026-11-16T05:03:13Z; wall time 328 s; total API cost $0.0316 (per provider: {'haiku': 0.031644}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8202 | 1 | Submitted | True | resolved | True | 3/3 | 0 | 28 | 0.031577035 | 284.2 | 140.25 | 143.77 | 0 | 27.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 28 | 0.031577 | 284.2 | 27.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (64 samples)
- Max 1-min load: 1.5029296875; min available memory: 13778 MB; max container CPU: 202.05%; max container memory: 842.3MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

