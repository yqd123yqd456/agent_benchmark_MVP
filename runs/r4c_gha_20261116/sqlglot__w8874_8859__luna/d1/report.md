# Round r4c_gha_20261116/sqlglot__w8874_8859__luna/d1

Finished 2026-11-16T03:54:07Z; wall time 265 s; total API cost $0.0220 (per provider: {'luna': 0.021975}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__w8874_8859 | 1 | Submitted | True | fail_and_regression | False | 4/5 | 1 | 21 | 0.021956470000000006 | 219.3 | 154.59 | 64.51 | 0 | 25.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 0 | 0 | 21 | 0.021956 | 219.3 | 25.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (52 samples)
- Max 1-min load: 2.63330078125; min available memory: 12772 MB; max container CPU: 396.74%; max container memory: 1.765GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

