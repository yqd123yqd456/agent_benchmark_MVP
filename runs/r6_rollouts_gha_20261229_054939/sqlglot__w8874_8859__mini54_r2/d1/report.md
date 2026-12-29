# Round r6_rollouts_gha_20261229_054939/sqlglot__w8874_8859__mini54_r2/d1

Finished 2026-12-29T05:58:29Z; wall time 166 s; total API cost $0.1636 (per provider: {'mini54_r2': 0.163572}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r2 | sqlglot__w8874_8859 | 1 | Submitted | True | functional_fail | False | 1/5 | 0 | 21 | 0.1634172 | 98.8 | 53.15 | 45.37 | 0 | 43.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r2 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 21 | 0.163417 | 98.8 | 43.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (32 samples)
- Max 1-min load: 3.64892578125; min available memory: 12954 MB; max container CPU: 394.66%; max container memory: 1.874GiB
- API retry log lines per condition: {'mini54_r2': 1}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

