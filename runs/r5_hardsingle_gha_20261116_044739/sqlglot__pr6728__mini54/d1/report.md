# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr6728__mini54/d1

Finished 2026-11-16T04:56:54Z; wall time 85 s; total API cost $0.0340 (per provider: {'mini54': 0.033973}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr6728 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 10 | 0.0338178 | 27.9 | 23.37 | 4.5 | 0 | 34.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 1 | 0 | 10 | 0.033818 | 27.9 | 34.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (16 samples)
- Max 1-min load: 1.34619140625; min available memory: 13959 MB; max container CPU: 203.07%; max container memory: 784.9MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

