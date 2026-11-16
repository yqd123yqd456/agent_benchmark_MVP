# Round dev20_gha_20261116/sqlglot__pr8762__luna/d1

Finished 2026-11-16T01:56:54Z; wall time 135 s; total API cost $0.0069 (per provider: {'luna': 0.006925}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8762 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 19 | 0.0069070600000000005 | 85.8 | 77.45 | 8.17 | 0 | 33.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 19 | 0.006907 | 85.8 | 33.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (26 samples)
- Max 1-min load: 2.46435546875; min available memory: 13494 MB; max container CPU: 205.11%; max container memory: 1.227GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

