# Round r4c_gha_20261116/sqlglot__w6728_6679__luna/d1

Finished 2026-11-16T03:56:28Z; wall time 236 s; total API cost $0.0130 (per provider: {'luna': 0.012968}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__w6728_6679 | 1 | Submitted | True | resolved | True | 5/5 | 0 | 20 | 0.012949575000000001 | 193.7 | 121.78 | 71.72 | 0 | 21.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 20 | 0.01295 | 193.7 | 21.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (46 samples)
- Max 1-min load: 3.08251953125; min available memory: 13807 MB; max container CPU: 396.24%; max container memory: 912MiB
- API retry log lines per condition: {'luna': 1}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

