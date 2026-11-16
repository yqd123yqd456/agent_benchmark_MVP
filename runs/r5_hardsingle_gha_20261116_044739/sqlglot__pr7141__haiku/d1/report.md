# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr7141__haiku/d1

Finished 2026-11-16T04:53:48Z; wall time 138 s; total API cost $0.0144 (per provider: {'haiku': 0.014407}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr7141 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 15 | 0.014339540000000001 | 84.9 | 66.53 | 18.27 | 0 | 39.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 15 | 0.01434 | 84.9 | 39.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (26 samples)
- Max 1-min load: 1.59619140625; min available memory: 13746 MB; max container CPU: 205.93%; max container memory: 1.037GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

