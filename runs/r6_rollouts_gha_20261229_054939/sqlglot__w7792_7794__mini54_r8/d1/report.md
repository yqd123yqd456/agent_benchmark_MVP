# Round r6_rollouts_gha_20261229_054939/sqlglot__w7792_7794__mini54_r8/d1

Finished 2026-12-29T06:19:56Z; wall time 718 s; total API cost $0.1221 (per provider: {'mini54_r8': 0.122069}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r8 | sqlglot__w7792_7794 | 1 | Submitted | True | fail_and_regression | False | 1/8 | 6 | 30 | 0.12191354999999997 | 666.6 | 655.43 | 10.93 | 0 | 26.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r8 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 30 | 0.121914 | 666.6 | 26.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (142 samples)
- Max 1-min load: 2.0302734375; min available memory: 14010 MB; max container CPU: 395.98%; max container memory: 911.1MiB
- API retry log lines per condition: {'mini54_r8': 1}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

