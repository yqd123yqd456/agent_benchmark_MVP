# Round r6_rollouts_gha_20261229_054939/sqlglot__w7792_7794__mini54_r1/d1

Finished 2026-12-29T05:55:59Z; wall time 108 s; total API cost $0.1568 (per provider: {'mini54_r1': 0.15682}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r1 | sqlglot__w7792_7794 | 1 | Submitted | True | functional_fail | False | 0/8 | 0 | 20 | 0.1566645 | 57.1 | 43.5 | 13.43 | 0 | 26.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r1 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 20 | 0.156665 | 57.1 | 26.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (20 samples)
- Max 1-min load: 2.9326171875; min available memory: 13938 MB; max container CPU: 396.28%; max container memory: 986.2MiB
- API retry log lines per condition: {'mini54_r1': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

