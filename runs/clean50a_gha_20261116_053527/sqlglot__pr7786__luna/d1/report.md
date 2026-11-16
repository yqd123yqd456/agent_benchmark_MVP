# Round clean50a_gha_20261116_053527/sqlglot__pr7786__luna/d1

Finished 2026-11-16T05:53:50Z; wall time 117 s; total API cost $0.0051 (per provider: {'luna': 0.005079}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7786 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 15 | 0.005061009999999999 | 56.2 | 47.72 | 8.4 | 0 | 33.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 15 | 0.005061 | 56.2 | 33.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (22 samples)
- Max 1-min load: 1.1318359375; min available memory: 14215 MB; max container CPU: 203.47%; max container memory: 651.8MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

