# Round r6_rollouts_gha_20261229_054939/sqlglot__w6807_6814__mini54_r8/d1

Finished 2026-12-29T06:06:29Z; wall time 95 s; total API cost $0.1606 (per provider: {'mini54_r8': 0.16058}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r8 | sqlglot__w6807_6814 | 1 | Submitted | True | functional_fail | False | 0/6 | 0 | 20 | 0.16042485000000004 | 61.3 | 52.51 | 8.66 | 0 | 18.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r8 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 20 | 0.160425 | 61.3 | 18.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (18 samples)
- Max 1-min load: 1.3212890625; min available memory: 13466 MB; max container CPU: 397.62%; max container memory: 836.9MiB
- API retry log lines per condition: {'mini54_r8': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

