# Round r6_rollouts_gha_20261229_054939/sqlglot__w6650_6671__mini54_r3/d1

Finished 2026-12-29T05:58:29Z; wall time 105 s; total API cost $0.1680 (per provider: {'mini54_r3': 0.16803}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r3 | sqlglot__w6650_6671 | 1 | Submitted | True | fail_and_regression | False | 0/4 | 642 | 27 | 0.16787505 | 61.2 | 54.23 | 6.86 | 0 | 25.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r3 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 27 | 0.167875 | 61.2 | 25.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (20 samples)
- Max 1-min load: 3.0556640625; min available memory: 13985 MB; max container CPU: 396.47%; max container memory: 840.8MiB
- API retry log lines per condition: {'mini54_r3': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

