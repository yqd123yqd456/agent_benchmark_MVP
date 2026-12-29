# Round r6_rollouts_gha_20261229_054939/sqlglot__w6728_6679__mini54_r6/d1

Finished 2026-12-29T06:05:34Z; wall time 106 s; total API cost $0.1180 (per provider: {'mini54_r6': 0.118026}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r6 | sqlglot__w6728_6679 | 1 | Submitted | True | functional_fail | False | 4/5 | 0 | 17 | 0.11787030000000001 | 57.6 | 43.74 | 13.68 | 0 | 28.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r6 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 17 | 0.11787 | 57.6 | 28.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (20 samples)
- Max 1-min load: 3.11474609375; min available memory: 13933 MB; max container CPU: 396.5%; max container memory: 951.7MiB
- API retry log lines per condition: {'mini54_r6': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

