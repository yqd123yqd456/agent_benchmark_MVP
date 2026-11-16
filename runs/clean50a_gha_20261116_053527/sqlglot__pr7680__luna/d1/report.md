# Round clean50a_gha_20261116_053527/sqlglot__pr7680__luna/d1

Finished 2026-11-16T05:41:10Z; wall time 156 s; total API cost $0.0132 (per provider: {'luna': 0.013243}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7680 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 28 | 0.01322424 | 110.9 | 100.2 | 10.55 | 0 | 20.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 28 | 0.013224 | 110.9 | 20.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (30 samples)
- Max 1-min load: 1.65771484375; min available memory: 14360 MB; max container CPU: 202.62%; max container memory: 432.3MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

