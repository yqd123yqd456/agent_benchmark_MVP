# Round r4c_gha_20261116/sqlglot__w9020_9024__luna/d1

Finished 2026-11-16T03:54:35Z; wall time 306 s; total API cost $0.0322 (per provider: {'luna': 0.032237}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__w9020_9024 | 1 | Submitted | True | regression | False | 7/7 | 1 | 39 | 0.0322135 | 263.1 | 244.03 | 18.73 | 0 | 27.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 0 | 0 | 39 | 0.032213 | 263.1 | 27.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (60 samples)
- Max 1-min load: 3.7138671875; min available memory: 12488 MB; max container CPU: 396.5%; max container memory: 1.823GiB
- API retry log lines per condition: {'luna': 2}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

