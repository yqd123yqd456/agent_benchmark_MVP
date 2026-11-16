# Round clean50b_gha_20261116_055636/sqlglot__pr7278__mini54/d1

Finished 2026-11-16T06:04:21Z; wall time 65 s; total API cost $0.0188 (per provider: {'mini54': 0.018823}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7278 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 8 | 0.018667800000000002 | 26.0 | 17.96 | 7.95 | 0 | 25.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 1 | 0 | 8 | 0.018668 | 26.0 | 25.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (12 samples)
- Max 1-min load: 2.1240234375; min available memory: 13480 MB; max container CPU: 205.38%; max container memory: 1.077GiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

