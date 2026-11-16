# Round clean50b_gha_20261116_055636/sqlglot__pr7656__luna/d1

Finished 2026-11-16T06:05:33Z; wall time 219 s; total API cost $0.0181 (per provider: {'luna': 0.018109}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7656 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 28 | 0.018090905 | 168.8 | 149.24 | 19.01 | 0 | 26.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 28 | 0.018091 | 168.8 | 26.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (42 samples)
- Max 1-min load: 0.7412109375; min available memory: 14150 MB; max container CPU: 202.9%; max container memory: 687MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

