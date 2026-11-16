# Round dev20_gha_20261116/sqlglot__pr8596__haiku/d1

Finished 2026-11-16T01:45:37Z; wall time 125 s; total API cost $0.0085 (per provider: {'haiku': 0.008508}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8596 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 13 | 0.008440810000000002 | 67.3 | 35.29 | 32.0 | 0 | 31.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 13 | 0.008441 | 67.3 | 31.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (24 samples)
- Max 1-min load: 2.07470703125; min available memory: 13563 MB; max container CPU: 206.4%; max container memory: 1003MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

