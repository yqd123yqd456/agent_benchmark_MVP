# Round clean50a_gha_20261116_053527/sqlglot__pr7786__mini54/d1

Finished 2026-11-16T05:51:52Z; wall time 676 s; total API cost $0.0241 (per provider: {'mini54': 0.024103}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7786 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 7 | 0.02394825 | 624.6 | 619.09 | 5.46 | 0 | 32.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 1 | 0 | 7 | 0.023948 | 624.6 | 32.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (134 samples)
- Max 1-min load: 1.5078125; min available memory: 14254 MB; max container CPU: 202.48%; max container memory: 653.1MiB
- API retry log lines per condition: {'mini54': 1}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

