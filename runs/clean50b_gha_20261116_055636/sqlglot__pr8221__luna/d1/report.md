# Round clean50b_gha_20261116_055636/sqlglot__pr8221__luna/d1

Finished 2026-11-16T06:08:25Z; wall time 176 s; total API cost $0.0084 (per provider: {'luna': 0.008427}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8221 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 15 | 0.0084085 | 128.5 | 72.87 | 55.49 | 0 | 28.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 15 | 0.008408 | 128.5 | 28.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (34 samples)
- Max 1-min load: 2.193359375; min available memory: 13978 MB; max container CPU: 203.64%; max container memory: 842.2MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

