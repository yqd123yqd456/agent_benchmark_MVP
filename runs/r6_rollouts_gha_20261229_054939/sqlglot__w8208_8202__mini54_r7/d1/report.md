# Round r6_rollouts_gha_20261229_054939/sqlglot__w8208_8202__mini54_r7/d1

Finished 2026-12-29T06:04:38Z; wall time 85 s; total API cost $0.1080 (per provider: {'mini54_r7': 0.108006}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | sqlglot__w8208_8202 | 1 | Submitted | True | fail_and_regression | False | 0/5 | 9 | 18 | 0.10785030000000001 | 55.8 | 44.55 | 11.08 | 0 | 17.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 18 | 0.10785 | 55.8 | 17.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (16 samples)
- Max 1-min load: 2.298828125; min available memory: 13486 MB; max container CPU: 397.23%; max container memory: 841.8MiB
- API retry log lines per condition: {'mini54_r7': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

