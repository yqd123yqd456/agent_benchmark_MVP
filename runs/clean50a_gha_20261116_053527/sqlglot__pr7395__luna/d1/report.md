# Round clean50a_gha_20261116_053527/sqlglot__pr7395__luna/d1

Finished 2026-11-16T05:40:16Z; wall time 87 s; total API cost $0.0042 (per provider: {'luna': 0.004211}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7395 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 13 | 0.004192434999999999 | 41.5 | 35.67 | 5.72 | 0 | 24.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 13 | 0.004192 | 41.5 | 24.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (16 samples)
- Max 1-min load: 1.3916015625; min available memory: 13464 MB; max container CPU: 208.17%; max container memory: 1.007GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

