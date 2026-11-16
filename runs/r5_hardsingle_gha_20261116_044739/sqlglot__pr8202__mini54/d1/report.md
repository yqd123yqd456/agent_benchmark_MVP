# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8202__mini54/d1

Finished 2026-11-16T04:53:17Z; wall time 116 s; total API cost $0.1514 (per provider: {'mini54': 0.151415}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr8202 | 1 | Submitted | True | functional_fail | False | 1/3 | 0 | 26 | 0.15126015000000004 | 72.9 | 58.88 | 13.83 | 0 | 27.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 26 | 0.15126 | 72.9 | 27.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (22 samples)
- Max 1-min load: 1.638671875; min available memory: 14288 MB; max container CPU: 203.4%; max container memory: 620.8MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

