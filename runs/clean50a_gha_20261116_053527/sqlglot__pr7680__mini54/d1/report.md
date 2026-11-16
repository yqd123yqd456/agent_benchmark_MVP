# Round clean50a_gha_20261116_053527/sqlglot__pr7680__mini54/d1

Finished 2026-11-16T05:46:03Z; wall time 115 s; total API cost $0.1807 (per provider: {'mini54': 0.180655}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7680 | 1 | LimitsExceeded | False | empty_patch | False | 0/1 |  | 40 | 0.18049965000000004 | 91.8 | 80.62 | 10.92 | 0 |  |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 0 | 0 | 0 | 40 | 0.1805 | 91.8 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (22 samples)
- Max 1-min load: 1.73486328125; min available memory: 14568 MB; max container CPU: 55.07%; max container memory: 19.7MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

