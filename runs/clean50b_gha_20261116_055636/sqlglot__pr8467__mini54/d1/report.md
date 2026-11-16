# Round clean50b_gha_20261116_055636/sqlglot__pr8467__mini54/d1

Finished 2026-11-16T06:03:49Z; wall time 85 s; total API cost $0.0443 (per provider: {'mini54': 0.044261}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr8467 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 15 | 0.044105250000000006 | 46.4 | 36.8 | 9.54 | 0 | 25.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 15 | 0.044105 | 46.4 | 25.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (16 samples)
- Max 1-min load: 1.4619140625; min available memory: 14132 MB; max container CPU: 203.81%; max container memory: 776MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

