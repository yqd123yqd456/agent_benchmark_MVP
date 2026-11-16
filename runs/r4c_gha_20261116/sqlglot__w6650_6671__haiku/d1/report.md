# Round r4c_gha_20261116/sqlglot__w6650_6671__haiku/d1

Finished 2026-11-16T04:05:59Z; wall time 457 s; total API cost $0.1852 (per provider: {'haiku': 0.185167}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__w6650_6671 | 1 | Submitted | True | resolved | True | 4/4 | 0 | 59 | 0.18509967000000002 | 414.3 | 296.21 | 117.39 | 0 | 28.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 59 | 0.1851 | 414.3 | 28.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (90 samples)
- Max 1-min load: 2.091796875; min available memory: 13978 MB; max container CPU: 396.87%; max container memory: 891.4MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

