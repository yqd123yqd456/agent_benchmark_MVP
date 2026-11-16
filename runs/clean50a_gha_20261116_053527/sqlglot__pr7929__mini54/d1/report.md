# Round clean50a_gha_20261116_053527/sqlglot__pr7929__mini54/d1

Finished 2026-11-16T05:41:25Z; wall time 128 s; total API cost $0.0519 (per provider: {'mini54': 0.05191}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7929 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 26 | 0.05175435 | 74.4 | 57.85 | 16.35 | 0 | 36.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 26 | 0.051754 | 74.4 | 36.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (24 samples)
- Max 1-min load: 1.98974609375; min available memory: 14217 MB; max container CPU: 202.24%; max container memory: 653.9MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

