# Round clean50a_gha_20261116_053527/sqlglot__pr9023__luna/d1

Finished 2026-11-16T05:44:53Z; wall time 135 s; total API cost $0.0083 (per provider: {'luna': 0.008307}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr9023 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 15 | 0.00828853 | 86.7 | 77.13 | 9.44 | 0 | 35.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 15 | 0.008289 | 86.7 | 35.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (26 samples)
- Max 1-min load: 0.69677734375; min available memory: 13526 MB; max container CPU: 201.76%; max container memory: 1.177GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

