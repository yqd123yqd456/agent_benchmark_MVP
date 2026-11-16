# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr7141__mini54/d1

Finished 2026-11-16T04:56:06Z; wall time 136 s; total API cost $0.1370 (per provider: {'mini54': 0.136988}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7141 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 31 | 0.13683315 | 84.8 | 67.57 | 16.89 | 0 | 39.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 31 | 0.136833 | 84.8 | 39.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (26 samples)
- Max 1-min load: 1.7392578125; min available memory: 14227 MB; max container CPU: 202.68%; max container memory: 689.9MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

