# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8574__luna/d1

Finished 2026-11-16T04:56:52Z; wall time 145 s; total API cost $0.0074 (per provider: {'luna': 0.007402}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8574 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 17 | 0.007383540000000001 | 101.2 | 88.94 | 12.13 | 0 | 29.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 17 | 0.007384 | 101.2 | 29.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (28 samples)
- Max 1-min load: 1.0244140625; min available memory: 13406 MB; max container CPU: 202.39%; max container memory: 1.098GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

