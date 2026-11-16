# Round clean50a_gha_20261116_053527/sqlglot__pr7778__mini54/d1

Finished 2026-11-16T05:41:41Z; wall time 86 s; total API cost $0.0336 (per provider: {'mini54': 0.033642}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7778 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 10 | 0.033487199999999995 | 30.1 | 23.25 | 6.72 | 0 | 30.5 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 1 | 0 | 10 | 0.033487 | 30.1 | 30.5 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (16 samples)
- Max 1-min load: 1.900390625; min available memory: 14229 MB; max container CPU: 202.52%; max container memory: 570.7MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

