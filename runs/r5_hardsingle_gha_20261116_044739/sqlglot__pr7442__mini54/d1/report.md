# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr7442__mini54/d1

Finished 2026-11-16T04:55:54Z; wall time 76 s; total API cost $0.0223 (per provider: {'mini54': 0.02233}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7442 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 10 | 0.0221748 | 20.5 | 15.39 | 5.01 | 0 | 32.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 1 | 0 | 10 | 0.022175 | 20.5 | 32.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (14 samples)
- Max 1-min load: 1.29638671875; min available memory: 14168 MB; max container CPU: 207.65%; max container memory: 571.8MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

