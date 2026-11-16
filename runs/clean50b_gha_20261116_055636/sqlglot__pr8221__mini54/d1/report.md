# Round clean50b_gha_20261116_055636/sqlglot__pr8221__mini54/d1

Finished 2026-11-16T06:05:27Z; wall time 127 s; total API cost $0.0704 (per provider: {'mini54': 0.070401}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr8221 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 23 | 0.07024590000000001 | 80.0 | 58.33 | 21.49 | 0 | 29.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 23 | 0.070246 | 80.0 | 29.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (24 samples)
- Max 1-min load: 1.61962890625; min available memory: 14106 MB; max container CPU: 208.03%; max container memory: 806.2MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

