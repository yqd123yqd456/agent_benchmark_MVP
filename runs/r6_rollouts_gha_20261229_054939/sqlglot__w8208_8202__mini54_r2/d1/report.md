# Round r6_rollouts_gha_20261229_054939/sqlglot__w8208_8202__mini54_r2/d1

Finished 2026-12-29T05:56:41Z; wall time 75 s; total API cost $0.0940 (per provider: {'mini54_r2': 0.093961}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r2 | sqlglot__w8208_8202 | 1 | Submitted | True | functional_fail | False | 1/5 | 0 | 14 | 0.09380595 | 45.3 | 31.22 | 13.94 | 0 | 17.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r2 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 14 | 0.093806 | 45.3 | 17.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (14 samples)
- Max 1-min load: 2.20361328125; min available memory: 13636 MB; max container CPU: 395.7%; max container memory: 896.1MiB
- API retry log lines per condition: {'mini54_r2': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

