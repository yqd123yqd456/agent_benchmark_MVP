# Round clean50b_gha_20261116_055636/sqlglot__pr8219__haiku/d1

Finished 2026-11-16T06:06:14Z; wall time 196 s; total API cost $0.0136 (per provider: {'haiku': 0.013564}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8219 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 14 | 0.01349741 | 148.5 | 70.04 | 78.42 | 0 | 21.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 14 | 0.013497 | 148.5 | 21.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (38 samples)
- Max 1-min load: 2.54248046875; min available memory: 13966 MB; max container CPU: 205.55%; max container memory: 674MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

