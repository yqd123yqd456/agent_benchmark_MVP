# Round clean50b_gha_20261116_055636/sqlglot__pr9043__luna/d1

Finished 2026-11-16T06:08:14Z; wall time 287 s; total API cost $0.0112 (per provider: {'luna': 0.011171}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr9043 | 1 | Submitted | True | functional_fail | False | 0/3 | 0 | 19 | 0.01115225 | 203.4 | 102.09 | 100.91 | 0 | 62.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 0 | 0 | 19 | 0.011152 | 203.4 | 62.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (56 samples)
- Max 1-min load: 1.501953125; min available memory: 13574 MB; max container CPU: 202.2%; max container memory: 1.292GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

