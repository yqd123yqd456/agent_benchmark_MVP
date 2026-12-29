# Round r6_rollouts_gha_20261229_054939/sqlglot__w8679_8682__mini54_r2/d1

Finished 2026-12-29T05:59:27Z; wall time 196 s; total API cost $0.2006 (per provider: {'mini54_r2': 0.200578}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r2 | sqlglot__w8679_8682 | 1 | Submitted | True | fail_and_regression | False | 0/8 | 915 | 28 | 0.20042235000000003 | 60.0 | 49.76 | 10.02 | 0 | 111.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r2 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 28 | 0.200422 | 60.0 | 111.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (38 samples)
- Max 1-min load: 3.6083984375; min available memory: 12888 MB; max container CPU: 398.15%; max container memory: 2.03GiB
- API retry log lines per condition: {'mini54_r2': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

