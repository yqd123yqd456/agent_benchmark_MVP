# Round clean50a_gha_20261116_053527/sqlglot__pr8938__haiku/d1

Finished 2026-11-16T05:42:08Z; wall time 85 s; total API cost $0.0053 (per provider: {'haiku': 0.005257}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8938 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 12 | 0.00519004 | 33.1 | 22.91 | 10.13 | 0 | 35.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 12 | 0.00519 | 33.1 | 35.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (16 samples)
- Max 1-min load: 0.94921875; min available memory: 13417 MB; max container CPU: 207.23%; max container memory: 1.189GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

