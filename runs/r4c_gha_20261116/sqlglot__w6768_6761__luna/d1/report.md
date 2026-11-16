# Round r4c_gha_20261116/sqlglot__w6768_6761__luna/d1

Finished 2026-11-16T04:08:48Z; wall time 257 s; total API cost $0.0274 (per provider: {'luna': 0.027416}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__w6768_6761 | 1 | Submitted | True | resolved | True | 4/4 | 0 | 28 | 0.027391699999999998 | 207.2 | 184.06 | 22.82 | 0 | 21.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 28 | 0.027392 | 207.2 | 21.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (50 samples)
- Max 1-min load: 2.0625; min available memory: 13927 MB; max container CPU: 398.75%; max container memory: 966.2MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

