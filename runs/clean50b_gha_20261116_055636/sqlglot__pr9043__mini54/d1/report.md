# Round clean50b_gha_20261116_055636/sqlglot__pr9043__mini54/d1

Finished 2026-11-16T06:03:24Z; wall time 157 s; total API cost $0.0396 (per provider: {'mini54': 0.039558}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr9043 | 1 | Submitted | True | functional_fail | False | 0/3 | 0 | 10 | 0.039402299999999994 | 66.2 | 27.18 | 38.95 | 0 | 63.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 10 | 0.039402 | 66.2 | 63.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (30 samples)
- Max 1-min load: 1.2119140625; min available memory: 13565 MB; max container CPU: 207.44%; max container memory: 1.307GiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

