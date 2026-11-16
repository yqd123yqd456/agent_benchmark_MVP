# Round clean50b_gha_20261116_055636/sqlglot__pr7955__haiku/d1

Finished 2026-11-16T06:05:38Z; wall time 138 s; total API cost $0.0030 (per provider: {'haiku': 0.002961}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr7955 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 7 | 0.0028935899999999997 | 83.0 | 18.57 | 64.37 | 0 | 36.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 7 | 0.002894 | 83.0 | 36.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (26 samples)
- Max 1-min load: 1.5751953125; min available memory: 13974 MB; max container CPU: 203.2%; max container memory: 659MiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

