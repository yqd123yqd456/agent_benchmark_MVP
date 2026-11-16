# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8897__mini54/d1

Finished 2026-11-16T04:59:29Z; wall time 135 s; total API cost $0.0976 (per provider: {'mini54': 0.097584}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr8897 | 1 | Submitted | True | fail_and_regression | False | 0/4 | 38 | 31 | 0.09742859999999998 | 64.0 | 53.42 | 10.23 | 0 | 54.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 31 | 0.097429 | 64.0 | 54.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (26 samples)
- Max 1-min load: 2.65771484375; min available memory: 13415 MB; max container CPU: 204.61%; max container memory: 1.183GiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

