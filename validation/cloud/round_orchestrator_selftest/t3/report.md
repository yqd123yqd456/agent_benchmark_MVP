# Round t3

Finished 2026-11-15T21:43:45Z; wall time 445 s; total API cost $0.0000 (per provider: {'none': 0.0}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a | sqlglot__pr8007 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 4 | 0.0 | 10.7 | 93.9 |
| a | sqlglot__pr9088 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 4 | 0.0 | 10.6 | 130.3 |
| b | sqlglot__pr8007 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 4 | 0.0 | 10.7 | 87.0 |
| b | sqlglot__pr9088 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 4 | 0.0 | 10.8 | 118.5 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| a | scripted | 2 | 2 | 1 | 0 | 8 | 0 | 21.3 | 224.2 |
| b | scripted | 2 | 2 | 1 | 0 | 8 | 0 | 21.5 | 205.5 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 4
- Max agent containers seen by the monitor: 6 (89 samples)
- Max 1-min load: 1.9736328125; min available memory: 13446 MB; max container CPU: 398.7%; max container memory: 1.992GiB
- API retry log lines per condition: {'a': 0, 'b': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

