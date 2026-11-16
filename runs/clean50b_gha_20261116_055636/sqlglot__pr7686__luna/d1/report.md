# Round clean50b_gha_20261116_055636/sqlglot__pr7686__luna/d1

Finished 2026-11-16T06:01:49Z; wall time 117 s; total API cost $0.0037 (per provider: {'luna': 0.003686}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7686 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 12 | 0.003667625 | 73.9 | 49.39 | 24.42 | 0 | 22.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 12 | 0.003668 | 73.9 | 22.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (22 samples)
- Max 1-min load: 2.39794921875; min available memory: 14075 MB; max container CPU: 203.19%; max container memory: 644.9MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

