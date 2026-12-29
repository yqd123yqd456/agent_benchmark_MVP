# Round r6_rollouts_gha_20261229_054939/sqlglot__w8679_8682__mini54_r3/d1

Finished 2026-12-29T06:01:17Z; wall time 108 s; total API cost $0.1115 (per provider: {'mini54_r3': 0.111466}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r3 | sqlglot__w8679_8682 | 1 | Submitted | True | fail_and_regression | False | 0/8 | 1 | 15 | 0.11131094999999999 | 48.1 | 36.38 | 11.62 | 0 | 33.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r3 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 15 | 0.111311 | 48.1 | 33.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (20 samples)
- Max 1-min load: 3.3408203125; min available memory: 12760 MB; max container CPU: 397.45%; max container memory: 2.099GiB
- API retry log lines per condition: {'mini54_r3': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

