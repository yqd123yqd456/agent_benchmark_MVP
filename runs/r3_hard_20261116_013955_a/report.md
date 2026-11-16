# Round r3_hard_20261116_013955_a

Finished 2026-11-16T01:49:33Z; wall time 370 s; total API cost $0.0371 (per provider: {'luna': 0.020046, 'haiku': 0.017088}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr6876 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 10 | 0.004668935 | 35.4 | 24.73 | 10.62 | 0 | 40.7 |
| haiku | sqlglot__pr7263 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 8 | 0.005841315 | 38.1 | 26.36 | 11.73 | 0 | 45.2 |
| haiku | sqlglot__pr8596 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 11 | 0.00651108 | 41.9 | 28.45 | 13.33 | 0 | 47.6 |
| luna | sqlglot__pr6876 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 20 | 0.009421359999999998 | 141.8 | 121.34 | 20.24 | 0 | 40.7 |
| luna | sqlglot__pr7263 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 10 | 0.00375565 | 58.2 | 47.83 | 10.31 | 0 | 39.4 |
| luna | sqlglot__pr8596 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 11 | 0.006850465 | 83.9 | 73.46 | 10.29 | 0 | 48.5 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 3 | 3 | 3 | 0 | 41 | 0.020027 | 283.9 | 128.6 |
| haiku | anthropic/claude-haiku-5-5 | 3 | 3 | 3 | 0 | 29 | 0.017021 | 115.4 | 133.5 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 4
- Max agent containers seen by the monitor: 5 (71 samples)
- Max 1-min load: 4.2744140625; min available memory: 13063 MB; max container CPU: 208.28%; max container memory: 1.091GiB
- API retry log lines per condition: {'luna': 0, 'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

