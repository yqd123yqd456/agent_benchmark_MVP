# Round r6_rollouts_gha_20261229_054939/sqlglot__w8679_8682__mini54_r1/d1

Finished 2026-12-29T05:56:09Z; wall time 126 s; total API cost $0.2326 (per provider: {'mini54_r1': 0.232615}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r1 | sqlglot__w8679_8682 | 1 | Submitted | True | fail_and_regression | False | 0/8 | 7 | 25 | 0.2324601 | 70.1 | 58.14 | 11.78 | 0 | 32.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r1 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 25 | 0.23246 | 70.1 | 32.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (24 samples)
- Max 1-min load: 3.42626953125; min available memory: 12791 MB; max container CPU: 397.49%; max container memory: 1.803GiB
- API retry log lines per condition: {'mini54_r1': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

