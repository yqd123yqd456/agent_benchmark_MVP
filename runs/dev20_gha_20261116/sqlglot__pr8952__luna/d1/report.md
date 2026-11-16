# Round dev20_gha_20261116/sqlglot__pr8952__luna/d1

Finished 2026-11-16T01:52:46Z; wall time 115 s; total API cost $0.0038 (per provider: {'luna': 0.003807}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8952 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 12 | 0.00378892 | 59.3 | 53.32 | 5.95 | 0 | 37.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 12 | 0.003789 | 59.3 | 37.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (22 samples)
- Max 1-min load: 2.45263671875; min available memory: 13316 MB; max container CPU: 202.0%; max container memory: 1.261GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

