# Round clean50b_gha_20261116_055636/sqlglot__pr8247__mini54/d1

Finished 2026-11-16T06:00:38Z; wall time 66 s; total API cost $0.0231 (per provider: {'mini54': 0.023115}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr8247 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 10 | 0.0229596 | 22.7 | 18.58 | 4.03 | 0 | 21.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 1 | 0 | 10 | 0.02296 | 22.7 | 21.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (12 samples)
- Max 1-min load: 1.4384765625; min available memory: 13952 MB; max container CPU: 201.42%; max container memory: 633.2MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

