# Round clean50b_gha_20261116_055636/sqlglot__pr7665__mini54/d1

Finished 2026-11-16T06:04:58Z; wall time 77 s; total API cost $0.0123 (per provider: {'mini54': 0.012298}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7665 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 7 | 0.0121431 | 20.7 | 16.63 | 4.03 | 0 | 36.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 1 | 0 | 7 | 0.012143 | 20.7 | 36.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (14 samples)
- Max 1-min load: 2.43994140625; min available memory: 14209 MB; max container CPU: 206.27%; max container memory: 645.1MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

