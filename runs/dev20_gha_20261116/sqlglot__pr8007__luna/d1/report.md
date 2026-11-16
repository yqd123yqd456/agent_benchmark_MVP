# Round dev20_gha_20261116/sqlglot__pr8007__luna/d1

Finished 2026-11-16T01:53:41Z; wall time 217 s; total API cost $0.0116 (per provider: {'luna': 0.011647}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8007 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 23 | 0.0116289 | 156.8 | 113.57 | 42.82 | 0 | 33.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 23 | 0.011629 | 156.8 | 33.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (42 samples)
- Max 1-min load: 1.78125; min available memory: 12933 MB; max container CPU: 206.43%; max container memory: 1.64GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

