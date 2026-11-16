# Round r4c_gha_20261116/sqlglot__w8667_8674__haiku/d1

Finished 2026-11-16T04:08:15Z; wall time 617 s; total API cost $0.1930 (per provider: {'haiku': 0.19298}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__w8667_8674 | 1 | Submitted | True | regression | False | 12/12 | 1 | 72 | 0.19291272999999998 | 552.7 | 266.91 | 284.88 | 0 | 40.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 0 | 0 | 72 | 0.192913 | 552.7 | 40.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (123 samples)
- Max 1-min load: 5.76708984375; min available memory: 12880 MB; max container CPU: 395.3%; max container memory: 1.737GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

