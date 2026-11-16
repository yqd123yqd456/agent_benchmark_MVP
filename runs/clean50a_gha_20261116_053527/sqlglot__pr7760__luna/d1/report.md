# Round clean50a_gha_20261116_053527/sqlglot__pr7760__luna/d1

Finished 2026-11-16T05:40:52Z; wall time 107 s; total API cost $0.0042 (per provider: {'luna': 0.004199}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7760 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 15 | 0.004180655 | 48.1 | 37.94 | 10.01 | 0 | 33.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 15 | 0.004181 | 48.1 | 33.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (20 samples)
- Max 1-min load: 2.57373046875; min available memory: 14248 MB; max container CPU: 202.37%; max container memory: 669.7MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

