# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr7398__luna/d1

Finished 2026-11-16T04:56:18Z; wall time 125 s; total API cost $0.0055 (per provider: {'luna': 0.005508}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7398 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 15 | 0.005489845000000001 | 73.0 | 61.73 | 11.11 | 0 | 30.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 15 | 0.00549 | 73.0 | 30.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (24 samples)
- Max 1-min load: 1.10400390625; min available memory: 13795 MB; max container CPU: 205.17%; max container memory: 1.009GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

