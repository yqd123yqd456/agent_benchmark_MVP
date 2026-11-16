# Round clean50a_gha_20261116_053527/sqlglot__pr8843__mini54/d1

Finished 2026-11-16T05:40:30Z; wall time 96 s; total API cost $0.0814 (per provider: {'mini54': 0.081415}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr8843 | 1 | RepeatedFormatError | False | empty_patch | False | 0/2 |  | 24 | 0.08125995 | 67.9 | 55.29 | 12.42 | 0 |  |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 0 | 0 | 0 | 24 | 0.08126 | 67.9 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (18 samples)
- Max 1-min load: 2.48095703125; min available memory: 14221 MB; max container CPU: 68.69%; max container memory: 11.09MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

