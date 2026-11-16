# Round clean50b_gha_20261116_055636/sqlglot__pr8144__mini54/d1

Finished 2026-11-16T06:02:31Z; wall time 66 s; total API cost $0.0222 (per provider: {'mini54': 0.022197}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr8144 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 9 | 0.022042199999999998 | 27.0 | 20.91 | 6.07 | 0 | 21.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 1 | 0 | 9 | 0.022042 | 27.0 | 21.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (12 samples)
- Max 1-min load: 1.06884765625; min available memory: 13965 MB; max container CPU: 207.05%; max container memory: 572.5MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

