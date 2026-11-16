# Round clean50b_gha_20261116_055636/sqlglot__pr7281__mini54/d1

Finished 2026-11-16T06:04:16Z; wall time 105 s; total API cost $0.0739 (per provider: {'mini54': 0.073926}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7281 | 1 | Submitted | True | regression | False | 1/1 | 4 | 18 | 0.07377075000000001 | 60.6 | 53.23 | 7.14 | 0 | 23.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 18 | 0.073771 | 60.6 | 23.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (20 samples)
- Max 1-min load: 1.630859375; min available memory: 14000 MB; max container CPU: 204.07%; max container memory: 701.9MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

