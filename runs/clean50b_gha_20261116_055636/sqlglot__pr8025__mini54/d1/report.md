# Round clean50b_gha_20261116_055636/sqlglot__pr8025__mini54/d1

Finished 2026-11-16T06:02:40Z; wall time 75 s; total API cost $0.0285 (per provider: {'mini54': 0.028452}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr8025 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 9 | 0.028296300000000003 | 31.2 | 27.21 | 3.98 | 0 | 20.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 1 | 0 | 9 | 0.028296 | 31.2 | 20.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (14 samples)
- Max 1-min load: 1.2177734375; min available memory: 13865 MB; max container CPU: 205.49%; max container memory: 604.6MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

