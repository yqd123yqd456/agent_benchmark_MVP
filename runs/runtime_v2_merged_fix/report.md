# Round runtime_v2_merged_fix

Finished 2026-11-15T23:19:07Z; wall time 190 s; total API cost $0.0000 (per provider: {'none': 0.0}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a | sqlglot__pr9088 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 4 | 0.0 | 12.4 | 0.0 | 12.41 | 0 | 173.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| a | scripted | 1 | 1 | 1 | 0 | 4 | 0 | 12.4 | 173.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (38 samples)
- Max 1-min load: 4.01806640625; min available memory: 10359 MB; max container CPU: 206.66%; max container memory: 2.037GiB
- API retry log lines per condition: {'a': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

