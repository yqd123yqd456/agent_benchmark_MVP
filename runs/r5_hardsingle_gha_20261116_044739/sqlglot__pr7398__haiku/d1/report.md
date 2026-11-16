# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr7398__haiku/d1

Finished 2026-11-16T04:52:55Z; wall time 86 s; total API cost $0.0077 (per provider: {'haiku': 0.007736}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr7398 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 16 | 0.007669414999999999 | 43.1 | 32.78 | 10.28 | 0 | 29.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 16 | 0.007669 | 43.1 | 29.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (16 samples)
- Max 1-min load: 1.591796875; min available memory: 13525 MB; max container CPU: 205.51%; max container memory: 1.002GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

