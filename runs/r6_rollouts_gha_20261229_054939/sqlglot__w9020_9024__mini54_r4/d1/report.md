# Round r6_rollouts_gha_20261229_054939/sqlglot__w9020_9024__mini54_r4/d1

Finished 2026-12-29T06:14:58Z; wall time 105 s; total API cost $0.1148 (per provider: {'mini54_r4': 0.114786}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | sqlglot__w9020_9024 | 1 | Submitted | True | functional_fail | False | 0/7 | 0 | 23 | 0.11463045000000002 | 66.3 | 53.77 | 12.36 | 0 | 28.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 23 | 0.11463 | 66.3 | 28.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (20 samples)
- Max 1-min load: 3.64111328125; min available memory: 12398 MB; max container CPU: 397.13%; max container memory: 1.919GiB
- API retry log lines per condition: {'mini54_r4': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

