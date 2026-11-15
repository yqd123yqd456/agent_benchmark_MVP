# Round t2

Finished 2026-11-15T21:36:20Z; wall time 9 s; total API cost $0.0000 (per provider: {'none': 0.0}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a | sqlglot__pr9088 | 3 | IndexError | False | infra_error | False |  |  | 2 | 0.0 | 0.1 |  |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| a | scripted | 1 | 0 | 0 | 1 | 2 | 0 | 0.1 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 3 (2 samples)
- Max 1-min load: 1.24072265625; min available memory: 15429 MB; max container CPU: 0.0%; max container memory: 1.07MiB
- API retry log lines per condition: {'a': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

## All attempts

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | eval_seconds | infra_error |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a | sqlglot__pr9088 | 1 | IndexError | False | infra_error | False |  |  | 2 | 0.0 | 0.3 |  | agent exit_status=IndexError: list index out of range |
| a | sqlglot__pr9088 | 2 | IndexError | False | infra_error | False |  |  | 2 | 0.0 | 0.1 |  | agent exit_status=IndexError: list index out of range |
| a | sqlglot__pr9088 | 3 | IndexError | False | infra_error | False |  |  | 2 | 0.0 | 0.1 |  | agent exit_status=IndexError: list index out of range |
