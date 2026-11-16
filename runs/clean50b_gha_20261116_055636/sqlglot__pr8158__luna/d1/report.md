# Round clean50b_gha_20261116_055636/sqlglot__pr8158__luna/d1

Finished 2026-11-16T06:04:19Z; wall time 167 s; total API cost $0.0045 (per provider: {'luna': 0.004514}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8158 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 12 | 0.004495135000000001 | 110.0 | 44.34 | 65.53 | 0 | 32.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 12 | 0.004495 | 110.0 | 32.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (32 samples)
- Max 1-min load: 1.55029296875; min available memory: 13952 MB; max container CPU: 200.68%; max container memory: 656.3MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

