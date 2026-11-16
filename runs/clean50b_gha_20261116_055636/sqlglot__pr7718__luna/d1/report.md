# Round clean50b_gha_20261116_055636/sqlglot__pr7718__luna/d1

Finished 2026-11-16T06:03:30Z; wall time 135 s; total API cost $0.0069 (per provider: {'luna': 0.006892}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7718 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 13 | 0.006873984999999999 | 95.7 | 54.45 | 41.07 | 0 | 22.5 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 13 | 0.006874 | 95.7 | 22.5 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (26 samples)
- Max 1-min load: 1.130859375; min available memory: 13847 MB; max container CPU: 203.54%; max container memory: 636.6MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

