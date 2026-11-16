# Round r4c_gha_20261116/sqlglot__w8778_8788__luna/d1

Finished 2026-11-16T04:03:11Z; wall time 256 s; total API cost $0.0286 (per provider: {'luna': 0.028553}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__w8778_8788 | 1 | Submitted | True | functional_fail | False | 12/13 | 0 | 29 | 0.02853474 | 214.9 | 194.07 | 20.63 | 0 | 26.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 0 | 0 | 29 | 0.028535 | 214.9 | 26.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (50 samples)
- Max 1-min load: 2.34130859375; min available memory: 12757 MB; max container CPU: 396.89%; max container memory: 1.791GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

