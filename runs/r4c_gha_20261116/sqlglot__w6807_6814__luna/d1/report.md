# Round r4c_gha_20261116/sqlglot__w6807_6814__luna/d1

Finished 2026-11-16T04:02:34Z; wall time 368 s; total API cost $0.0340 (per provider: {'luna': 0.03401}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__w6807_6814 | 1 | Submitted | True | resolved | True | 6/6 | 0 | 53 | 0.033991345 | 317.9 | 284.39 | 32.71 | 0 | 28.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 53 | 0.033991 | 317.9 | 28.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (72 samples)
- Max 1-min load: 2.38037109375; min available memory: 13928 MB; max container CPU: 398.24%; max container memory: 935.5MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

