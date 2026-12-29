# Round clean50b_gha_20261116_055636/sqlglot__pr8219__mini54/d1

Finished 2026-11-16T06:08:11Z; wall time 115 s; total API cost $0.0402 (per provider: {'mini54': 0.040248}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr8219 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 12 | 0.0400932 | 68.2 | 28.83 | 39.13 | 0 | 22.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 1 | 0 | 12 | 0.040093 | 68.2 | 22.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (22 samples)
- Max 1-min load: 2.326171875; min available memory: 13969 MB; max container CPU: 209.22%; max container memory: 670.7MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

