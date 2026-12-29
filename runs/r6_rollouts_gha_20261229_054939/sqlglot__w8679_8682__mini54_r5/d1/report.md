# Round r6_rollouts_gha_20261229_054939/sqlglot__w8679_8682__mini54_r5/d1

Finished 2026-12-29T06:17:03Z; wall time 206 s; total API cost $0.3494 (per provider: {'mini54_r5': 0.349418}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r5 | sqlglot__w8679_8682 | 1 | Submitted | True | fail_and_regression | False | 1/8 | 15 | 49 | 0.349263 | 149.8 | 127.88 | 21.45 | 0 | 32.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r5 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 49 | 0.349263 | 149.8 | 32.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (40 samples)
- Max 1-min load: 3.0263671875; min available memory: 13010 MB; max container CPU: 394.51%; max container memory: 1.821GiB
- API retry log lines per condition: {'mini54_r5': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

