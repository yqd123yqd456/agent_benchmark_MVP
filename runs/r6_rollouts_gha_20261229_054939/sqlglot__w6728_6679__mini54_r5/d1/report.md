# Round r6_rollouts_gha_20261229_054939/sqlglot__w6728_6679__mini54_r5/d1

Finished 2026-12-29T06:03:46Z; wall time 96 s; total API cost $0.0993 (per provider: {'mini54_r5': 0.099348}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r5 | sqlglot__w6728_6679 | 1 | Submitted | True | functional_fail | False | 1/5 | 0 | 20 | 0.0991932 | 53.8 | 39.35 | 14.3 | 0 | 29.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r5 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 20 | 0.099193 | 53.8 | 29.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (18 samples)
- Max 1-min load: 2.65087890625; min available memory: 13527 MB; max container CPU: 398.67%; max container memory: 1.208GiB
- API retry log lines per condition: {'mini54_r5': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

