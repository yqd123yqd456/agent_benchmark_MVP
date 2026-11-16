# Round clean50a_gha_20261116_053527/sqlglot__pr7136__luna/d1

Finished 2026-11-16T05:44:01Z; wall time 105 s; total API cost $0.0080 (per provider: {'luna': 0.008012}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7136 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 15 | 0.007988434999999999 | 64.1 | 57.35 | 6.65 | 0 | 24.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 15 | 0.007988 | 64.1 | 24.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (20 samples)
- Max 1-min load: 0.974609375; min available memory: 13892 MB; max container CPU: 203.68%; max container memory: 723.7MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

