# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8694__mini54/d1

Finished 2026-11-16T04:52:59Z; wall time 87 s; total API cost $0.0347 (per provider: {'mini54': 0.034671}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr8694 | 1 | Submitted | True | functional_fail | False | 0/2 | 0 | 9 | 0.034516200000000004 | 25.0 | 20.67 | 4.23 | 0 | 46.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 9 | 0.034516 | 25.0 | 46.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (16 samples)
- Max 1-min load: 3.09228515625; min available memory: 13655 MB; max container CPU: 208.47%; max container memory: 1.149GiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

