# Round r4c_gha_20261116/sqlglot__w6807_6814__mini54/d1

Finished 2026-11-16T03:56:25Z; wall time 138 s; total API cost $0.1425 (per provider: {'mini54': 0.14248}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__w6807_6814 | 1 | Submitted | True | fail_and_regression | False | 0/6 | 3 | 23 | 0.14232509999999998 | 76.1 | 63.93 | 11.77 | 0 | 32.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 23 | 0.142325 | 76.1 | 32.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (26 samples)
- Max 1-min load: 3.80615234375; min available memory: 13952 MB; max container CPU: 396.1%; max container memory: 841.8MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

