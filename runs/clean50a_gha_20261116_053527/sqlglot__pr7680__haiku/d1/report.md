# Round clean50a_gha_20261116_053527/sqlglot__pr7680__haiku/d1

Finished 2026-11-16T05:44:07Z; wall time 175 s; total API cost $0.0146 (per provider: {'haiku': 0.014608}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr7680 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 19 | 0.014541055000000004 | 128.4 | 68.7 | 59.59 | 0 | 20.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 19 | 0.014541 | 128.4 | 20.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (34 samples)
- Max 1-min load: 1.8115234375; min available memory: 12921 MB; max container CPU: 204.09%; max container memory: 1.651GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

