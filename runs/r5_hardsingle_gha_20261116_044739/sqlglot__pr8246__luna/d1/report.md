# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8246__luna/d1

Finished 2026-11-16T04:58:12Z; wall time 195 s; total API cost $0.0120 (per provider: {'luna': 0.012006}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8246 | 1 | Submitted | True | resolved | True | 3/3 | 0 | 20 | 0.011987909999999997 | 147.7 | 136.88 | 10.74 | 0 | 22.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 20 | 0.011988 | 147.7 | 22.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (38 samples)
- Max 1-min load: 1.68115234375; min available memory: 13875 MB; max container CPU: 203.58%; max container memory: 641.8MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

