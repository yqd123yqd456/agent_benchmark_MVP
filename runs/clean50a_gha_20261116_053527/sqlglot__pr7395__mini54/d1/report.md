# Round clean50a_gha_20261116_053527/sqlglot__pr7395__mini54/d1

Finished 2026-11-16T05:42:20Z; wall time 65 s; total API cost $0.0270 (per provider: {'mini54': 0.02702}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7395 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 7 | 0.026864849999999996 | 19.0 | 14.21 | 4.71 | 0 | 23.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 1 | 0 | 7 | 0.026865 | 19.0 | 23.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (12 samples)
- Max 1-min load: 1.2236328125; min available memory: 13454 MB; max container CPU: 202.35%; max container memory: 1021MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

