# Round r4c_gha_20261116/sqlglot__w6728_6679__haiku/d1

Finished 2026-11-16T03:50:54Z; wall time 207 s; total API cost $0.0117 (per provider: {'haiku': 0.011653}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__w6728_6679 | 1 | Submitted | True | resolved | True | 5/5 | 0 | 16 | 0.011586404999999996 | 160.5 | 50.9 | 109.48 | 0 | 22.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 16 | 0.011586 | 160.5 | 22.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (40 samples)
- Max 1-min load: 2.4638671875; min available memory: 13867 MB; max container CPU: 393.99%; max container memory: 925.8MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

