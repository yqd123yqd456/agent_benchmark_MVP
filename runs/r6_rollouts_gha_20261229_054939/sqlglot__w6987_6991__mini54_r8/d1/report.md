# Round r6_rollouts_gha_20261229_054939/sqlglot__w6987_6991__mini54_r8/d1

Finished 2026-12-29T06:04:35Z; wall time 85 s; total API cost $0.0691 (per provider: {'mini54_r8': 0.069089}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r8 | sqlglot__w6987_6991 | 1 | Submitted | True | functional_fail | False | 1/4 | 0 | 14 | 0.06893400000000001 | 51.3 | 41.92 | 9.31 | 0 | 18.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r8 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 14 | 0.068934 | 51.3 | 18.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (16 samples)
- Max 1-min load: 1.9130859375; min available memory: 13221 MB; max container CPU: 398.3%; max container memory: 1.316GiB
- API retry log lines per condition: {'mini54_r8': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

