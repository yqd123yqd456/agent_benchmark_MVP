# Round clean50a_gha_20261116_053527/sqlglot__pr9023__mini54/d1

Finished 2026-11-16T05:42:36Z; wall time 85 s; total API cost $0.0437 (per provider: {'mini54': 0.043736}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr9023 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 10 | 0.04358025000000001 | 29.6 | 24.12 | 5.38 | 0 | 36.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 1 | 0 | 10 | 0.04358 | 29.6 | 36.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (16 samples)
- Max 1-min load: 1.85791015625; min available memory: 13433 MB; max container CPU: 203.19%; max container memory: 1.174GiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

