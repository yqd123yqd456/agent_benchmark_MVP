# Round dev20_gha_20261116/sqlglot__pr8905__luna/d2

Finished 2026-11-16T02:15:39Z; wall time 106 s; total API cost $0.0034 (per provider: {'luna': 0.003435}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8905 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 9 | 0.003417035 | 47.7 | 41.62 | 5.98 | 0 | 36.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 0 | 0 | 9 | 0.003417 | 47.7 | 36.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (20 samples)
- Max 1-min load: 2.05419921875; min available memory: 13400 MB; max container CPU: 201.77%; max container memory: 1.159GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

