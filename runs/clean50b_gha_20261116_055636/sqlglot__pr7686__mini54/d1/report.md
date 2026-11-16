# Round clean50b_gha_20261116_055636/sqlglot__pr7686__mini54/d1

Finished 2026-11-16T06:04:13Z; wall time 55 s; total API cost $0.0192 (per provider: {'mini54': 0.019189}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7686 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 7 | 0.019034099999999998 | 16.9 | 14.82 | 2.07 | 0 | 21.5 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 1 | 0 | 7 | 0.019034 | 16.9 | 21.5 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (10 samples)
- Max 1-min load: 1.32666015625; min available memory: 14258 MB; max container CPU: 202.67%; max container memory: 648.5MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

