# Round clean50a_gha_20261116_053527/sqlglot__pr7514__mini54/d1

Finished 2026-11-16T05:39:45Z; wall time 67 s; total API cost $0.0310 (per provider: {'mini54': 0.030959}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7514 | 1 | Submitted | True | functional_fail | False | 0/2 | 0 | 9 | 0.03080355 | 22.8 | 18.45 | 4.33 | 0 | 22.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 9 | 0.030804 | 22.8 | 22.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (12 samples)
- Max 1-min load: 1.7373046875; min available memory: 14013 MB; max container CPU: 207.34%; max container memory: 612.6MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

