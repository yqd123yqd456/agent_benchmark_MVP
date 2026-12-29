# Round r6_rollouts_gha_20261229_054939/sqlglot__w6768_6761__mini54_r7/d1

Finished 2026-12-29T06:25:53Z; wall time 107 s; total API cost $0.1304 (per provider: {'mini54_r7': 0.13037}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | sqlglot__w6768_6761 | 1 | RepeatedFormatError | False | empty_patch | False | 0/4 |  | 27 | 0.13021455 | 79.3 | 67.55 | 11.52 | 0 |  |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | openai/gpt-5.4-mini | 1 | 0 | 0 | 0 | 27 | 0.130215 | 79.3 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (20 samples)
- Max 1-min load: 2.4697265625; min available memory: 14549 MB; max container CPU: 94.64%; max container memory: 48.16MiB
- API retry log lines per condition: {'mini54_r7': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

