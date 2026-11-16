# Round clean50b_gha_20261116_055636/sqlglot__pr7737__mini54/d1

Finished 2026-11-16T06:03:32Z; wall time 105 s; total API cost $0.0959 (per provider: {'mini54': 0.095883}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7737 | 1 | RepeatedFormatError | False | empty_patch | False | 0/1 |  | 25 | 0.0957273 | 86.9 | 68.61 | 18.19 | 0 |  |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 0 | 0 | 0 | 25 | 0.095727 | 86.9 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (20 samples)
- Max 1-min load: 0.4404296875; min available memory: 14110 MB; max container CPU: 95.55%; max container memory: 110.4MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

