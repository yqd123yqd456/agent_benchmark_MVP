# Round r4c_gha_20261116/sqlglot__w9020_9024__mini54/d1

Finished 2026-11-16T03:49:26Z; wall time 126 s; total API cost $0.1235 (per provider: {'mini54': 0.123483}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__w9020_9024 | 1 | Submitted | True | functional_fail | False | 1/7 | 0 | 25 | 0.12332775000000001 | 84.9 | 73.06 | 11.66 | 0 | 29.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 25 | 0.123328 | 84.9 | 29.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (24 samples)
- Max 1-min load: 2.8544921875; min available memory: 12652 MB; max container CPU: 397.48%; max container memory: 1.736GiB
- API retry log lines per condition: {'mini54': 2}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

