# Round dev20_gha_20261116/sqlglot__pr8632__luna/d1

Finished 2026-11-16T01:52:52Z; wall time 147 s; total API cost $0.0061 (per provider: {'luna': 0.006147}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8632 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 14 | 0.006122739999999999 | 78.6 | 67.79 | 10.7 | 0 | 45.5 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 14 | 0.006123 | 78.6 | 45.5 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (28 samples)
- Max 1-min load: 1.7802734375; min available memory: 13698 MB; max container CPU: 206.54%; max container memory: 990.9MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

