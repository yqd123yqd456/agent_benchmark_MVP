# Round r6_rollouts_gha_20261229_054939/sqlglot__w6768_6761__mini54_r1/d1

Finished 2026-12-29T05:57:15Z; wall time 169 s; total API cost $0.1864 (per provider: {'mini54_r1': 0.186423}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r1 | sqlglot__w6768_6761 | 1 | Submitted | True | fail_and_regression | False | 1/4 | 686 | 21 | 0.18626745 | 57.6 | 45.12 | 12.31 | 0 | 87.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r1 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 21 | 0.186267 | 57.6 | 87.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (32 samples)
- Max 1-min load: 3.3330078125; min available memory: 14057 MB; max container CPU: 399.01%; max container memory: 850MiB
- API retry log lines per condition: {'mini54_r1': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

