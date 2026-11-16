# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8122__luna/d1

Finished 2026-11-16T04:56:19Z; wall time 147 s; total API cost $0.0073 (per provider: {'luna': 0.007305}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8122 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 12 | 0.007286394999999999 | 88.0 | 76.25 | 11.59 | 0 | 36.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 12 | 0.007286 | 88.0 | 36.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (28 samples)
- Max 1-min load: 1.52392578125; min available memory: 14253 MB; max container CPU: 202.16%; max container memory: 656.7MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

