# Round clean50b_gha_20261116_055636/sqlglot__pr7656__mini54/d1

Finished 2026-11-16T06:01:52Z; wall time 117 s; total API cost $0.0780 (per provider: {'mini54': 0.077994}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7656 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 20 | 0.0778383 | 67.2 | 56.57 | 9.85 | 0 | 27.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 20 | 0.077838 | 67.2 | 27.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (22 samples)
- Max 1-min load: 2.17529296875; min available memory: 14228 MB; max container CPU: 203.96%; max container memory: 660.2MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

