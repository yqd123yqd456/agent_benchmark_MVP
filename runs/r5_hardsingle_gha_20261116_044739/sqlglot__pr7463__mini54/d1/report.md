# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr7463__mini54/d1

Finished 2026-11-16T04:52:59Z; wall time 127 s; total API cost $0.1213 (per provider: {'mini54': 0.121343}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7463 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 26 | 0.12118785000000003 | 77.3 | 68.03 | 9.08 | 0 | 22.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 26 | 0.121188 | 77.3 | 22.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (24 samples)
- Max 1-min load: 0.8701171875; min available memory: 13849 MB; max container CPU: 204.18%; max container memory: 576.2MiB
- API retry log lines per condition: {'mini54': 1}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

