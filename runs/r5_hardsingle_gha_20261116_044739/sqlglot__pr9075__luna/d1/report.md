# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr9075__luna/d1

Finished 2026-11-16T04:53:35Z; wall time 146 s; total API cost $0.0091 (per provider: {'luna': 0.009141}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr9075 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 18 | 0.009122560000000002 | 95.8 | 85.15 | 10.49 | 0 | 38.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 18 | 0.009123 | 95.8 | 38.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (28 samples)
- Max 1-min load: 2.2001953125; min available memory: 13453 MB; max container CPU: 209.58%; max container memory: 1.174GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

