# Round r6_rollouts_gha_20261229_054939/sqlglot__w6987_6991__mini54_r3/d1

Finished 2026-12-29T05:57:49Z; wall time 85 s; total API cost $0.1329 (per provider: {'mini54_r3': 0.132894}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r3 | sqlglot__w6987_6991 | 1 | Submitted | True | regression | False | 4/4 | 1 | 23 | 0.1327383 | 56.2 | 45.72 | 10.37 | 0 | 18.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r3 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 23 | 0.132738 | 56.2 | 18.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (16 samples)
- Max 1-min load: 1.6884765625; min available memory: 13454 MB; max container CPU: 397.32%; max container memory: 988.4MiB
- API retry log lines per condition: {'mini54_r3': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

