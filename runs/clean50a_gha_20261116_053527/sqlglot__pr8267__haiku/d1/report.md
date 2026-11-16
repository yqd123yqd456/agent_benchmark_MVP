# Round clean50a_gha_20261116_053527/sqlglot__pr8267__haiku/d1

Finished 2026-11-16T05:39:27Z; wall time 55 s; total API cost $0.0019 (per provider: {'haiku': 0.00194}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8267 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 6 | 0.0018730249999999997 | 11.4 | 8.61 | 2.75 | 0 | 22.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 6 | 0.001873 | 11.4 | 22.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (10 samples)
- Max 1-min load: 1.68896484375; min available memory: 14023 MB; max container CPU: 210.2%; max container memory: 618.4MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

