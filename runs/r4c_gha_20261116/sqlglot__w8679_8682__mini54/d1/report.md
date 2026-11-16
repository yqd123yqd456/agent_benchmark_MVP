# Round r4c_gha_20261116/sqlglot__w8679_8682__mini54/d1

Finished 2026-11-16T03:56:58Z; wall time 148 s; total API cost $0.1123 (per provider: {'mini54': 0.11227}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__w8679_8682 | 1 | Submitted | True | fail_and_regression | False | 0/8 | 10 | 25 | 0.11211434999999999 | 77.1 | 64.25 | 12.42 | 0 | 47.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 25 | 0.112114 | 77.1 | 47.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (28 samples)
- Max 1-min load: 4.193359375; min available memory: 12800 MB; max container CPU: 396.82%; max container memory: 1.988GiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

