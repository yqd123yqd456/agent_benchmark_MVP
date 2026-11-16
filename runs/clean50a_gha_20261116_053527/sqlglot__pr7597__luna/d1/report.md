# Round clean50a_gha_20261116_053527/sqlglot__pr7597__luna/d1

Finished 2026-11-16T05:43:05Z; wall time 155 s; total API cost $0.0131 (per provider: {'luna': 0.013118}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7597 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 20 | 0.013099715000000001 | 111.4 | 101.14 | 10.08 | 0 | 21.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 20 | 0.0131 | 111.4 | 21.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (30 samples)
- Max 1-min load: 1.13134765625; min available memory: 13942 MB; max container CPU: 201.38%; max container memory: 667.8MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

