# Round clean50b_gha_20261116_055636/sqlglot__pr8324__luna/d1

Finished 2026-11-16T06:02:16Z; wall time 156 s; total API cost $0.0082 (per provider: {'luna': 0.00822}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8324 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 16 | 0.008201135 | 114.9 | 88.88 | 25.96 | 0 | 24.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 16 | 0.008201 | 114.9 | 24.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (30 samples)
- Max 1-min load: 1.61376953125; min available memory: 13742 MB; max container CPU: 203.35%; max container memory: 625.7MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

