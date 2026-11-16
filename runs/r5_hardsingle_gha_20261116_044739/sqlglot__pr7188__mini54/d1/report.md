# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr7188__mini54/d1

Finished 2026-11-16T04:56:11Z; wall time 95 s; total API cost $0.0977 (per provider: {'mini54': 0.097667}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7188 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 20 | 0.09751140000000001 | 53.6 | 45.56 | 7.77 | 0 | 23.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 20 | 0.097511 | 53.6 | 23.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (18 samples)
- Max 1-min load: 1.26513671875; min available memory: 13936 MB; max container CPU: 205.12%; max container memory: 694.9MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

