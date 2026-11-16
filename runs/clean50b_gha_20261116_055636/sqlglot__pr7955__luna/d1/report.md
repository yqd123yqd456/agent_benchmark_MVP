# Round clean50b_gha_20261116_055636/sqlglot__pr7955__luna/d1

Finished 2026-11-16T06:03:18Z; wall time 179 s; total API cost $0.0042 (per provider: {'luna': 0.00415}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7955 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 11 | 0.004131865 | 116.3 | 48.93 | 67.27 | 0 | 36.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 11 | 0.004132 | 116.3 | 36.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (34 samples)
- Max 1-min load: 1.98681640625; min available memory: 13801 MB; max container CPU: 206.15%; max container memory: 661.5MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

