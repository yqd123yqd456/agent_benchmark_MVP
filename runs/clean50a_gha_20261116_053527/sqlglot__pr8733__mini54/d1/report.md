# Round clean50a_gha_20261116_053527/sqlglot__pr8733__mini54/d1

Finished 2026-11-16T05:57:11Z; wall time 136 s; total API cost $0.1477 (per provider: {'mini54': 0.147651}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr8733 | 1 | RepeatedFormatError | False | empty_patch | False | 0/1 |  | 37 | 0.14749605000000002 | 107.6 | 92.89 | 14.28 | 0 |  |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 0 | 0 | 0 | 37 | 0.147496 | 107.6 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (26 samples)
- Max 1-min load: 0.77099609375; min available memory: 14536 MB; max container CPU: 74.8%; max container memory: 43.82MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

