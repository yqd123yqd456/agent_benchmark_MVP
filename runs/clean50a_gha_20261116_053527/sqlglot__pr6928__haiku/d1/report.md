# Round clean50a_gha_20261116_053527/sqlglot__pr6928__haiku/d1

Finished 2026-11-16T05:43:05Z; wall time 66 s; total API cost $0.0023 (per provider: {'haiku': 0.002255}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr6928 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 7 | 0.00218805 | 13.4 | 10.77 | 2.64 | 0 | 30.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 7 | 0.002188 | 13.4 | 30.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (12 samples)
- Max 1-min load: 1.87109375; min available memory: 14251 MB; max container CPU: 202.21%; max container memory: 664.1MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

