# Round clean50a_gha_20261116_053527/sqlglot__pr8843__haiku/d1

Finished 2026-11-16T05:48:12Z; wall time 264 s; total API cost $0.0295 (per provider: {'haiku': 0.029549}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8843 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 18 | 0.02948158 | 211.3 | 150.05 | 61.18 | 0 | 33.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 18 | 0.029482 | 211.3 | 33.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (52 samples)
- Max 1-min load: 2.046875; min available memory: 12875 MB; max container CPU: 205.97%; max container memory: 1.421GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

