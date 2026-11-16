# Round clean50b_gha_20261116_055636/sqlglot__pr8324__mini54/d1

Finished 2026-11-16T06:06:03Z; wall time 76 s; total API cost $0.0272 (per provider: {'mini54': 0.027156}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr8324 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 9 | 0.027000599999999996 | 33.5 | 24.49 | 8.94 | 0 | 23.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 1 | 0 | 9 | 0.027001 | 33.5 | 23.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (14 samples)
- Max 1-min load: 1.55859375; min available memory: 13934 MB; max container CPU: 205.39%; max container memory: 673.8MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

