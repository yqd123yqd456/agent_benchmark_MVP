# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8694__luna/d1

Finished 2026-11-16T04:56:38Z; wall time 217 s; total API cost $0.0101 (per provider: {'luna': 0.010132}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8694 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 17 | 0.010114054999999999 | 150.6 | 101.71 | 48.79 | 0 | 46.5 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 17 | 0.010114 | 150.6 | 46.5 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (42 samples)
- Max 1-min load: 2.17431640625; min available memory: 13691 MB; max container CPU: 210.04%; max container memory: 1.151GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

