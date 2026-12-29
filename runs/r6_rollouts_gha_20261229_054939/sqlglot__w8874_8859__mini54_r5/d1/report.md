# Round r6_rollouts_gha_20261229_054939/sqlglot__w8874_8859__mini54_r5/d1

Finished 2026-12-29T06:06:53Z; wall time 136 s; total API cost $0.1692 (per provider: {'mini54_r5': 0.169151}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r5 | sqlglot__w8874_8859 | 1 | Submitted | True | functional_fail | False | 1/5 | 0 | 29 | 0.16899555 | 75.6 | 56.29 | 19.04 | 0 | 41.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r5 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 29 | 0.168996 | 75.6 | 41.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (26 samples)
- Max 1-min load: 4.4912109375; min available memory: 12717 MB; max container CPU: 396.59%; max container memory: 2.304GiB
- API retry log lines per condition: {'mini54_r5': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

