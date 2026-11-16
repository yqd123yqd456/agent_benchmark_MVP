# Round r4c_gha_20261116/sqlglot__w8667_8674__mini54/d1

Finished 2026-11-16T04:12:25Z; wall time 247 s; total API cost $0.1274 (per provider: {'mini54': 0.127359}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__w8667_8674 | 1 | Submitted | True | fail_and_regression | False | 0/12 | 138 | 24 | 0.12720389999999998 | 79.5 | 67.64 | 11.42 | 0 | 147.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 24 | 0.127204 | 79.5 | 147.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (48 samples)
- Max 1-min load: 4.9248046875; min available memory: 12971 MB; max container CPU: 396.11%; max container memory: 1.877GiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

