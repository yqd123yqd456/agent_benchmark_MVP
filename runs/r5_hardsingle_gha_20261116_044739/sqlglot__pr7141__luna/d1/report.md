# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr7141__luna/d1

Finished 2026-11-16T04:59:06Z; wall time 177 s; total API cost $0.0091 (per provider: {'luna': 0.00912}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7141 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 15 | 0.009101590000000001 | 124.0 | 111.87 | 11.99 | 0 | 38.5 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 15 | 0.009102 | 124.0 | 38.5 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (34 samples)
- Max 1-min load: 1.47119140625; min available memory: 14243 MB; max container CPU: 202.39%; max container memory: 645.5MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

