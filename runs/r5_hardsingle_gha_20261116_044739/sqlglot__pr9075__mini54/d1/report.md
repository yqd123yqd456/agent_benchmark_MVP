# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr9075__mini54/d1

Finished 2026-11-16T04:58:36Z; wall time 114 s; total API cost $0.0882 (per provider: {'mini54': 0.0882}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr9075 | 1 | Submitted | True | fail_and_regression | False | 0/1 | 2 | 25 | 0.08804490000000001 | 58.8 | 49.18 | 9.33 | 0 | 38.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 25 | 0.088045 | 58.8 | 38.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (22 samples)
- Max 1-min load: 0.7578125; min available memory: 13440 MB; max container CPU: 207.11%; max container memory: 1.045GiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

