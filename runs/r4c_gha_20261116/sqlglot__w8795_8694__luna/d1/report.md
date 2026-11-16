# Round r4c_gha_20261116/sqlglot__w8795_8694__luna/d1

Finished 2026-11-16T03:59:28Z; wall time 717 s; total API cost $0.0829 (per provider: {'luna': 0.082916}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__w8795_8694 | 1 | Submitted | True | fail_and_regression | False | 4/7 | 2 | 84 | 0.08289804000000002 | 664.5 | 565.08 | 98.24 | 0 | 32.5 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 0 | 0 | 84 | 0.082898 | 664.5 | 32.5 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (143 samples)
- Max 1-min load: 3.47509765625; min available memory: 13465 MB; max container CPU: 398.79%; max container memory: 1.387GiB
- API retry log lines per condition: {'luna': 9}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

