# Round r4c_gha_20261116/sqlglot__w8208_8202__luna/d1

Finished 2026-11-16T04:04:49Z; wall time 838 s; total API cost $0.0529 (per provider: {'luna': 0.052937}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__w8208_8202 | 1 | Submitted | True | resolved | True | 5/5 | 0 | 50 | 0.052918709999999994 | 793.8 | 404.39 | 388.65 | 0 | 27.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 50 | 0.052919 | 793.8 | 27.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (167 samples)
- Max 1-min load: 2.5078125; min available memory: 13769 MB; max container CPU: 396.62%; max container memory: 976.3MiB
- API retry log lines per condition: {'luna': 2}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

