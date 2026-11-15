# Round badkey_selftest

Finished 2026-11-15T21:47:42Z; wall time 10 s; total API cost $0.0000 (per provider: {'anthropic': 0.0, 'openai': 0.0}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| haiku | anthropic/claude-haiku-5-5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 0
- Max agent containers seen by the monitor: 0 (0 samples)
- Max 1-min load: 0.0; min available memory: None MB; max container CPU: 0.0%; max container memory: None
- API retry log lines per condition: {'luna': 0, 'haiku': 0}
- Missing model/task combinations: ['luna/sqlglot__pr9088', 'luna/sqlglot__pr8007', 'haiku/sqlglot__pr9088', 'haiku/sqlglot__pr8007']

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

