# Round clean50a_gha_20261116_053527/sqlglot__pr6884__mini54/d1

Finished 2026-11-16T05:41:25Z; wall time 66 s; total API cost $0.0361 (per provider: {'mini54': 0.036081}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr6884 | 1 | RepeatedFormatError | False | empty_patch | False | 0/2 |  | 14 | 0.035925900000000004 | 43.9 | 35.84 | 7.73 | 0 |  |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 0 | 0 | 0 | 14 | 0.035926 | 43.9 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (12 samples)
- Max 1-min load: 0.7373046875; min available memory: 14539 MB; max container CPU: 82.5%; max container memory: 48.69MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

