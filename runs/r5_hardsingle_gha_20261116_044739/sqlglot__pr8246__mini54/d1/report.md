# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8246__mini54/d1

Finished 2026-11-16T04:54:55Z; wall time 95 s; total API cost $0.0720 (per provider: {'mini54': 0.071989}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr8246 | 1 | Submitted | True | functional_fail | False | 1/3 | 0 | 16 | 0.07183424999999999 | 47.8 | 38.78 | 8.97 | 0 | 22.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 16 | 0.071834 | 47.8 | 22.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (18 samples)
- Max 1-min load: 1.322265625; min available memory: 13932 MB; max container CPU: 201.05%; max container memory: 648.1MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

