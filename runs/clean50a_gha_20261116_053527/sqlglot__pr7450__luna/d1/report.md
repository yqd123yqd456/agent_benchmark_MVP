# Round clean50a_gha_20261116_053527/sqlglot__pr7450__luna/d1

Finished 2026-11-16T05:43:09Z; wall time 95 s; total API cost $0.0053 (per provider: {'luna': 0.005252}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7450 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 15 | 0.005228304999999999 | 55.5 | 48.21 | 7.22 | 0 | 21.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 0 | 0 | 15 | 0.005228 | 55.5 | 21.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (18 samples)
- Max 1-min load: 1.18115234375; min available memory: 14013 MB; max container CPU: 205.29%; max container memory: 576.9MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

