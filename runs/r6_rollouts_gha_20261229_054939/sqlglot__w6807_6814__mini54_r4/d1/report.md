# Round r6_rollouts_gha_20261229_054939/sqlglot__w6807_6814__mini54_r4/d1

Finished 2026-12-29T05:59:35Z; wall time 85 s; total API cost $0.1711 (per provider: {'mini54_r4': 0.171092}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | sqlglot__w6807_6814 | 1 | Submitted | True | functional_fail | False | 0/6 | 0 | 20 | 0.17093699999999995 | 48.9 | 41.57 | 7.24 | 0 | 18.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 20 | 0.170937 | 48.9 | 18.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (16 samples)
- Max 1-min load: 2.07568359375; min available memory: 13728 MB; max container CPU: 398.37%; max container memory: 966.3MiB
- API retry log lines per condition: {'mini54_r4': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

