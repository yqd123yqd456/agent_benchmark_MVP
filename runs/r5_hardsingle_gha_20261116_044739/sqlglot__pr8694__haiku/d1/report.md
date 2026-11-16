# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8694__haiku/d1

Finished 2026-11-16T05:01:36Z; wall time 296 s; total API cost $0.0163 (per provider: {'haiku': 0.016264}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8694 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 18 | 0.016197234999999997 | 233.6 | 72.26 | 161.19 | 0 | 46.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 18 | 0.016197 | 233.6 | 46.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (58 samples)
- Max 1-min load: 1.52001953125; min available memory: 13627 MB; max container CPU: 208.21%; max container memory: 1.132GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

