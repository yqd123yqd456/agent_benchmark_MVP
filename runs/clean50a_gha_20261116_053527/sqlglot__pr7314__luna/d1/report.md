# Round clean50a_gha_20261116_053527/sqlglot__pr7314__luna/d1

Finished 2026-11-16T05:39:55Z; wall time 77 s; total API cost $0.0022 (per provider: {'luna': 0.002203}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7314 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 10 | 0.00218454 | 32.1 | 26.08 | 5.98 | 0 | 22.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 10 | 0.002185 | 32.1 | 22.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (14 samples)
- Max 1-min load: 1.6611328125; min available memory: 13966 MB; max container CPU: 203.32%; max container memory: 706.1MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

