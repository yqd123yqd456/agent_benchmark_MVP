# Round runtime_v2_scripted_empty

Finished 2026-11-15T23:14:05Z; wall time 10 s; total API cost $0.0000 (per provider: {'none': 0.0}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a | sqlglot__pr8007 | 1 | Submitted | False | empty_patch | False | 0/1 |  | 2 | 0.0 | 3.6 | 0.0 | 3.58 | 0 |  |
| a | sqlglot__pr9088 | 1 | Submitted | False | empty_patch | False | 0/2 |  | 2 | 0.0 | 1.5 | 0.0 | 1.49 | 0 |  |
| b | sqlglot__pr8007 | 1 | Submitted | False | empty_patch | False | 0/1 |  | 2 | 0.0 | 3.7 | 0.0 | 3.66 | 0 |  |
| b | sqlglot__pr9088 | 1 | Submitted | False | empty_patch | False | 0/2 |  | 2 | 0.0 | 1.4 | 0.0 | 1.43 | 0 |  |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| a | scripted | 2 | 2 | 0 | 0 | 4 | 0 | 5.1 | 0 |
| b | scripted | 2 | 2 | 0 | 0 | 4 | 0 | 5.1 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 4
- Max agent containers seen by the monitor: 4 (2 samples)
- Max 1-min load: 2.45263671875; min available memory: 12308 MB; max container CPU: 100.81%; max container memory: 1.003GiB
- API retry log lines per condition: {'a': 0, 'b': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

