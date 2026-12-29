# Round r6_rollouts_gha_20261229_054939/sqlglot__w8679_8682__mini54_r4/d1

Finished 2026-12-29T06:13:35Z; wall time 736 s; total API cost $0.1652 (per provider: {'mini54_r4': 0.165246}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | sqlglot__w8679_8682 | 1 | Submitted | True | fail_and_regression | False | 2/8 | 26 | 26 | 0.16509030000000002 | 686.8 | 665.97 | 20.62 | 0 | 32.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 26 | 0.16509 | 686.8 | 32.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (146 samples)
- Max 1-min load: 2.6826171875; min available memory: 12988 MB; max container CPU: 395.72%; max container memory: 1.765GiB
- API retry log lines per condition: {'mini54_r4': 2}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

