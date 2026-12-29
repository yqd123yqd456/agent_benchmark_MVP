# Round r6_rollouts_gha_20261229_054939/sqlglot__w8667_8674__mini54_r2/d1

Finished 2026-12-29T05:56:53Z; wall time 105 s; total API cost $0.3443 (per provider: {'mini54_r2': 0.344274}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r2 | sqlglot__w8667_8674 | 1 | RepeatedFormatError | False | empty_patch | False | 0/12 |  | 37 | 0.3441183 | 77.8 | 64.19 | 13.32 | 0 |  |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r2 | openai/gpt-5.4-mini | 1 | 0 | 0 | 0 | 37 | 0.344118 | 77.8 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (20 samples)
- Max 1-min load: 3.32568359375; min available memory: 14265 MB; max container CPU: 54.5%; max container memory: 12.91MiB
- API retry log lines per condition: {'mini54_r2': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

