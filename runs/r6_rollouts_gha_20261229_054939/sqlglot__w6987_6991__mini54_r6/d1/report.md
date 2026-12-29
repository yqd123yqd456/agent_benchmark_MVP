# Round r6_rollouts_gha_20261229_054939/sqlglot__w6987_6991__mini54_r6/d1

Finished 2026-12-29T06:01:30Z; wall time 75 s; total API cost $0.0521 (per provider: {'mini54_r6': 0.052106}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r6 | sqlglot__w6987_6991 | 1 | Submitted | True | functional_fail | False | 1/4 | 0 | 13 | 0.051950400000000015 | 46.2 | 38.57 | 7.55 | 0 | 18.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r6 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 13 | 0.05195 | 46.2 | 18.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (14 samples)
- Max 1-min load: 2.310546875; min available memory: 13274 MB; max container CPU: 397.92%; max container memory: 1.273GiB
- API retry log lines per condition: {'mini54_r6': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

