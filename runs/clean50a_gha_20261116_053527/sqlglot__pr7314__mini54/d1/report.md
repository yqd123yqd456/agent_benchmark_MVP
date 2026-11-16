# Round clean50a_gha_20261116_053527/sqlglot__pr7314__mini54/d1

Finished 2026-11-16T05:42:17Z; wall time 74 s; total API cost $0.0263 (per provider: {'mini54': 0.026333}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7314 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 11 | 0.02617755 | 30.4 | 22.98 | 7.35 | 0 | 22.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 1 | 0 | 11 | 0.026178 | 30.4 | 22.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (14 samples)
- Max 1-min load: 0.9931640625; min available memory: 13860 MB; max container CPU: 201.03%; max container memory: 722MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

