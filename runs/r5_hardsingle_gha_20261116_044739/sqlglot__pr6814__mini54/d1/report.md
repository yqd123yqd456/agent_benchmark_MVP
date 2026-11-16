# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr6814__mini54/d1

Finished 2026-11-16T04:55:51Z; wall time 117 s; total API cost $0.0855 (per provider: {'mini54': 0.085511}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr6814 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 19 | 0.08535615000000002 | 54.6 | 43.96 | 10.5 | 0 | 43.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 19 | 0.085356 | 54.6 | 43.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (22 samples)
- Max 1-min load: 3.611328125; min available memory: 14164 MB; max container CPU: 202.89%; max container memory: 723.2MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

