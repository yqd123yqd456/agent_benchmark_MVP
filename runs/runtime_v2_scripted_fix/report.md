# Round runtime_v2_scripted_fix

Finished 2026-11-15T23:16:45Z; wall time 276 s; total API cost $0.0000 (per provider: {'none': 0.0}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a | sqlglot__pr9088 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 4 | 0.0 | 18.5 | 238.4 |
| b | sqlglot__pr9088 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 4 | 0.0 | 18.5 | 241.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| a | scripted | 1 | 1 | 1 | 0 | 4 | 0 | 18.5 | 238.4 |
| b | scripted | 1 | 1 | 1 | 0 | 4 | 0 | 18.5 | 241.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 2
- Max agent containers seen by the monitor: 4 (55 samples)
- Max 1-min load: 4.06640625; min available memory: 10352 MB; max container CPU: 141.13%; max container memory: 2.037GiB
- API retry log lines per condition: {'a': 0, 'b': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

