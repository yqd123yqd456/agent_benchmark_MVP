# Round r6_rollouts_gha_20261229_054939/sqlglot__w8795_8694__mini54_r5/d1

Finished 2026-12-29T06:03:00Z; wall time 115 s; total API cost $0.1427 (per provider: {'mini54_r5': 0.142698}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r5 | sqlglot__w8795_8694 | 1 | Submitted | True | functional_fail | False | 1/7 | 0 | 33 | 0.14254229999999996 | 74.2 | 58.37 | 15.58 | 0 | 28.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r5 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 33 | 0.142542 | 74.2 | 28.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (22 samples)
- Max 1-min load: 2.2255859375; min available memory: 12451 MB; max container CPU: 400.39%; max container memory: 1.882GiB
- API retry log lines per condition: {'mini54_r5': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

