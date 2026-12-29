# Round r6_rollouts_gha_20261229_054939/sqlglot__w8874_8859__mini54_r6/d1

Finished 2026-12-29T06:09:22Z; wall time 147 s; total API cost $0.1479 (per provider: {'mini54_r6': 0.14788}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r6 | sqlglot__w8874_8859 | 1 | Submitted | True | functional_fail | False | 2/5 | 0 | 24 | 0.14772449999999998 | 82.5 | 43.37 | 38.89 | 0 | 41.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r6 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 24 | 0.147724 | 82.5 | 41.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (28 samples)
- Max 1-min load: 3.82177734375; min available memory: 12900 MB; max container CPU: 397.04%; max container memory: 1.903GiB
- API retry log lines per condition: {'mini54_r6': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

