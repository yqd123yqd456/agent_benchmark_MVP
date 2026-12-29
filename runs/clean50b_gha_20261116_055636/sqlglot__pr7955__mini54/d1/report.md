# Round clean50b_gha_20261116_055636/sqlglot__pr7955__mini54/d1

Finished 2026-11-16T06:07:07Z; wall time 87 s; total API cost $0.0262 (per provider: {'mini54': 0.026185}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7955 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 9 | 0.02602965 | 30.5 | 22.47 | 7.95 | 0 | 36.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 9 | 0.02603 | 30.5 | 36.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (16 samples)
- Max 1-min load: 1.40771484375; min available memory: 14204 MB; max container CPU: 203.79%; max container memory: 647.3MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

