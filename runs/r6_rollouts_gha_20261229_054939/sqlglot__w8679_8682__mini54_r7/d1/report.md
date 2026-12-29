# Round r6_rollouts_gha_20261229_054939/sqlglot__w8679_8682__mini54_r7/d1

Finished 2026-12-29T06:22:01Z; wall time 126 s; total API cost $0.2378 (per provider: {'mini54_r7': 0.237821}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | sqlglot__w8679_8682 | 1 | RepeatedFormatError | False | empty_patch | False | 0/8 |  | 39 | 0.23766570000000012 | 101.0 | 86.27 | 14.39 | 0 |  |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | openai/gpt-5.4-mini | 1 | 0 | 0 | 0 | 39 | 0.237666 | 101.0 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (24 samples)
- Max 1-min load: 2.8369140625; min available memory: 14554 MB; max container CPU: 40.18%; max container memory: 1.707MiB
- API retry log lines per condition: {'mini54_r7': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

