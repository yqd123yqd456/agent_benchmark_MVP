# Round r4c_gha_20261116/sqlglot__w8778_8788__mini54/d1

Finished 2026-11-16T03:58:53Z; wall time 225 s; total API cost $0.0822 (per provider: {'mini54': 0.082215}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__w8778_8788 | 1 | Submitted | True | functional_fail | False | 1/13 | 0 | 18 | 0.08205945000000002 | 61.1 | 52.05 | 8.94 | 0 | 147.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 18 | 0.082059 | 61.1 | 147.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (44 samples)
- Max 1-min load: 3.033203125; min available memory: 8166 MB; max container CPU: 398.16%; max container memory: 6GiB
- API retry log lines per condition: {'mini54': 1}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

