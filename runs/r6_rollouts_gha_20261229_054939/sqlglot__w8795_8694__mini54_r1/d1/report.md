# Round r6_rollouts_gha_20261229_054939/sqlglot__w8795_8694__mini54_r1/d1

Finished 2026-12-29T05:55:59Z; wall time 126 s; total API cost $0.3130 (per provider: {'mini54_r1': 0.313032}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r1 | sqlglot__w8795_8694 | 1 | RepeatedFormatError | False | empty_patch | False | 0/7 |  | 46 | 0.31287705 | 100.1 | 84.75 | 15.05 | 0 |  |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r1 | openai/gpt-5.4-mini | 1 | 0 | 0 | 0 | 46 | 0.312877 | 100.1 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (24 samples)
- Max 1-min load: 2.94677734375; min available memory: 14258 MB; max container CPU: 75.88%; max container memory: 33.07MiB
- API retry log lines per condition: {'mini54_r1': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

