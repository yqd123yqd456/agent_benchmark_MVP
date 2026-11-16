# Round clean50b_gha_20261116_055636/sqlglot__pr7718__mini54/d1

Finished 2026-11-16T06:01:13Z; wall time 96 s; total API cost $0.0672 (per provider: {'mini54': 0.0672}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7718 | 1 | Submitted | True | fail_and_regression | False | 0/1 | 2 | 22 | 0.06704429999999999 | 52.4 | 44.43 | 7.85 | 0 | 22.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 22 | 0.067044 | 52.4 | 22.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (18 samples)
- Max 1-min load: 1.25634765625; min available memory: 13950 MB; max container CPU: 201.65%; max container memory: 489.4MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

