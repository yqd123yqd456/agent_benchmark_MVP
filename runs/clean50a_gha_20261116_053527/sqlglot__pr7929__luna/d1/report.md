# Round clean50a_gha_20261116_053527/sqlglot__pr7929__luna/d1

Finished 2026-11-16T05:44:54Z; wall time 207 s; total API cost $0.0075 (per provider: {'luna': 0.007457}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7929 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 15 | 0.007433105000000001 | 147.0 | 66.57 | 80.31 | 0 | 35.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 15 | 0.007433 | 147.0 | 35.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (40 samples)
- Max 1-min load: 1.1298828125; min available memory: 12869 MB; max container CPU: 203.01%; max container memory: 1.651GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

