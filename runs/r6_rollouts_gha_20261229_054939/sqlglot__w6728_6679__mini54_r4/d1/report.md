# Round r6_rollouts_gha_20261229_054939/sqlglot__w6728_6679__mini54_r4/d1

Finished 2026-12-29T06:02:08Z; wall time 156 s; total API cost $0.2003 (per provider: {'mini54_r4': 0.200342}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | sqlglot__w6728_6679 | 1 | Submitted | True | functional_fail | False | 3/5 | 0 | 36 | 0.20018699999999995 | 110.3 | 85.39 | 24.55 | 0 | 28.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 36 | 0.200187 | 110.3 | 28.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (30 samples)
- Max 1-min load: 2.521484375; min available memory: 13996 MB; max container CPU: 398.63%; max container memory: 877.2MiB
- API retry log lines per condition: {'mini54_r4': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

