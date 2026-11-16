# Round clean50b_gha_20261116_055636/sqlglot__pr8158__mini54/d1

Finished 2026-11-16T06:01:30Z; wall time 96 s; total API cost $0.0419 (per provider: {'mini54': 0.041949}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr8158 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 13 | 0.04179329999999999 | 42.0 | 33.05 | 8.87 | 0 | 33.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 13 | 0.041793 | 42.0 | 33.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (18 samples)
- Max 1-min load: 0.84814453125; min available memory: 14137 MB; max container CPU: 202.32%; max container memory: 745.3MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

