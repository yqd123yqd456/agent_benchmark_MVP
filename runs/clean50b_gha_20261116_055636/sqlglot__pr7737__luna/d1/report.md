# Round clean50b_gha_20261116_055636/sqlglot__pr7737__luna/d1

Finished 2026-11-16T06:06:10Z; wall time 156 s; total API cost $0.0082 (per provider: {'luna': 0.008184}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7737 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 18 | 0.008166065 | 117.2 | 68.84 | 48.27 | 0 | 21.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 18 | 0.008166 | 117.2 | 21.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (30 samples)
- Max 1-min load: 1.71630859375; min available memory: 13501 MB; max container CPU: 204.23%; max container memory: 586.9MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

