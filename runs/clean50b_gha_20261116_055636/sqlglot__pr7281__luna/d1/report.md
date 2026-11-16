# Round clean50b_gha_20261116_055636/sqlglot__pr7281__luna/d1

Finished 2026-11-16T06:06:52Z; wall time 155 s; total API cost $0.0077 (per provider: {'luna': 0.007674}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7281 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 15 | 0.0076554449999999994 | 113.1 | 87.26 | 25.64 | 0 | 22.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 15 | 0.007655 | 113.1 | 22.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (30 samples)
- Max 1-min load: 1.46337890625; min available memory: 13902 MB; max container CPU: 204.85%; max container memory: 733.2MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

