# Round dev20_gha_20261116/sqlglot__pr7631__luna/d1

Finished 2026-11-16T01:43:11Z; wall time 107 s; total API cost $0.0039 (per provider: {'luna': 0.003883}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7631 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 11 | 0.003864295 | 58.3 | 53.67 | 4.6 | 0 | 27.5 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 11 | 0.003864 | 58.3 | 27.5 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (20 samples)
- Max 1-min load: 1.7412109375; min available memory: 14282 MB; max container CPU: 202.41%; max container memory: 639.7MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

