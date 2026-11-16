# Round r4c_gha_20261116/sqlglot__w6728_6679__mini54/d1

Finished 2026-11-16T03:52:30Z; wall time 95 s; total API cost $0.0787 (per provider: {'mini54': 0.078725}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__w6728_6679 | 1 | Submitted | True | resolved | True | 5/5 | 0 | 17 | 0.07857000000000001 | 51.4 | 42.66 | 8.45 | 0 | 21.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 1 | 0 | 17 | 0.07857 | 51.4 | 21.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (18 samples)
- Max 1-min load: 2.21923828125; min available memory: 13959 MB; max container CPU: 396.26%; max container memory: 910.7MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

