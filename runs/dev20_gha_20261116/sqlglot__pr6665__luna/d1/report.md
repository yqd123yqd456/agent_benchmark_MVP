# Round dev20_gha_20261116/sqlglot__pr6665__luna/d1

Finished 2026-11-16T01:50:00Z; wall time 176 s; total API cost $0.0087 (per provider: {'luna': 0.008686}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr6665 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 18 | 0.008661825 | 129.6 | 98.06 | 31.28 | 0 | 23.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 18 | 0.008662 | 129.6 | 23.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (34 samples)
- Max 1-min load: 0.9072265625; min available memory: 13819 MB; max container CPU: 205.55%; max container memory: 772.2MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

