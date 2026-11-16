# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8674__mini54/d1

Finished 2026-11-16T04:52:42Z; wall time 96 s; total API cost $0.0672 (per provider: {'mini54': 0.067197}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr8674 | 1 | Submitted | True | functional_fail | False | 2/4 | 0 | 13 | 0.0670419 | 45.4 | 37.54 | 7.83 | 0 | 31.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 13 | 0.067042 | 45.4 | 31.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (18 samples)
- Max 1-min load: 1.037109375; min available memory: 13460 MB; max container CPU: 202.67%; max container memory: 1.035GiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

