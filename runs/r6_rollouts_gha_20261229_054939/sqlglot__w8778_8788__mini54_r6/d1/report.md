# Round r6_rollouts_gha_20261229_054939/sqlglot__w8778_8788__mini54_r6/d1

Finished 2026-12-29T06:29:57Z; wall time 496 s; total API cost $0.0933 (per provider: {'mini54_r6': 0.093347}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r6 | sqlglot__w8778_8788 | 1 | Submitted | True | fail_and_regression | False | 1/13 | 499 | 17 | 0.09319154999999998 | 47.2 | 38.86 | 8.16 | 0 | 421.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r6 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 17 | 0.093192 | 47.2 | 421.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (98 samples)
- Max 1-min load: 5.234375; min available memory: 13174 MB; max container CPU: 398.44%; max container memory: 1.607GiB
- API retry log lines per condition: {'mini54_r6': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

