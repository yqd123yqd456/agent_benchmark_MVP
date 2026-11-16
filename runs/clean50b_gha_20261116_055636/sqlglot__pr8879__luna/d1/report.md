# Round clean50b_gha_20261116_055636/sqlglot__pr8879__luna/d1

Finished 2026-11-16T06:03:06Z; wall time 115 s; total API cost $0.0042 (per provider: {'luna': 0.004202}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8879 | 1 | Submitted | True | resolved | True | 4/4 | 0 | 13 | 0.00418327 | 59.5 | 49.73 | 9.68 | 0 | 36.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 13 | 0.004183 | 59.5 | 36.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (22 samples)
- Max 1-min load: 1.8994140625; min available memory: 13427 MB; max container CPU: 204.15%; max container memory: 1.084GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

