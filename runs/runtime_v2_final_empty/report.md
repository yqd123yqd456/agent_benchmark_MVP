# Round runtime_v2_final_empty

Finished 2026-11-15T23:19:00Z; wall time 5 s; total API cost $0.0000 (per provider: {'none': 0.0}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a | sqlglot__pr9088 | 1 | Submitted | False | empty_patch | False | 0/2 |  | 2 | 0.0 | 0.7 | 0.0 | 0.64 | 0 |  |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| a | scripted | 1 | 1 | 0 | 0 | 2 | 0 | 0.7 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (1 samples)
- Max 1-min load: 2.26953125; min available memory: 13525 MB; max container CPU: 100.31%; max container memory: 939.9MiB
- API retry log lines per condition: {'a': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

