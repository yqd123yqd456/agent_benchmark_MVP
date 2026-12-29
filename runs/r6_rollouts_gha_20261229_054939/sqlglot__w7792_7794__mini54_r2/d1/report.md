# Round r6_rollouts_gha_20261229_054939/sqlglot__w7792_7794__mini54_r2/d1

Finished 2026-12-29T05:57:38Z; wall time 97 s; total API cost $0.1514 (per provider: {'mini54_r2': 0.151398}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r2 | sqlglot__w7792_7794 | 1 | Submitted | True | functional_fail | False | 2/8 | 0 | 23 | 0.15124260000000003 | 56.0 | 43.09 | 12.66 | 0 | 24.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r2 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 23 | 0.151243 | 56.0 | 24.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (18 samples)
- Max 1-min load: 2.3779296875; min available memory: 13979 MB; max container CPU: 395.95%; max container memory: 914.9MiB
- API retry log lines per condition: {'mini54_r2': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

