# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8202__luna/d1

Finished 2026-11-16T04:57:44Z; wall time 266 s; total API cost $0.0160 (per provider: {'luna': 0.015979}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8202 | 1 | Submitted | True | functional_fail | False | 2/3 | 0 | 23 | 0.015960665000000002 | 222.6 | 163.78 | 58.51 | 0 | 28.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 0 | 0 | 23 | 0.015961 | 222.6 | 28.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (52 samples)
- Max 1-min load: 1.78759765625; min available memory: 14121 MB; max container CPU: 210.44%; max container memory: 759MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

