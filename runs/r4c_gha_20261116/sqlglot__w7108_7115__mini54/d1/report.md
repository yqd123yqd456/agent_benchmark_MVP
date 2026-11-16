# Round r4c_gha_20261116/sqlglot__w7108_7115__mini54/d1

Finished 2026-11-16T03:54:02Z; wall time 95 s; total API cost $0.0577 (per provider: {'mini54': 0.057662}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__w7108_7115 | 1 | Submitted | True | functional_fail | False | 5/8 | 0 | 13 | 0.05750685 | 57.8 | 47.09 | 10.58 | 0 | 18.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 13 | 0.057507 | 57.8 | 18.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (18 samples)
- Max 1-min load: 1.8505859375; min available memory: 13588 MB; max container CPU: 399.82%; max container memory: 983.2MiB
- API retry log lines per condition: {'mini54': 1}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

