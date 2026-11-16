# Round r4c_gha_20261116/sqlglot__w7792_7794__mini54/d1

Finished 2026-11-16T04:04:14Z; wall time 275 s; total API cost $0.4341 (per provider: {'mini54': 0.434096}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__w7792_7794 | 1 | RepeatedFormatError | False | empty_patch | False | 0/8 |  | 71 | 0.43394039999999984 | 254.1 | 231.55 | 21.83 | 0 |  |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 0 | 0 | 0 | 71 | 0.43394 | 254.1 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (54 samples)
- Max 1-min load: 1.63232421875; min available memory: 14253 MB; max container CPU: 47.14%; max container memory: 48.19MiB
- API retry log lines per condition: {'mini54': 15}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

