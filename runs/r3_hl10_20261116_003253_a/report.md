# Round r3_hl10_20261116_003253_a

Finished 2026-11-16T00:49:02Z; wall time 567 s; total API cost $0.0492 (per provider: {'luna': 0.02228, 'haiku': 0.026934}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8284 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 13 | 0.0068001799999999986 | 99.9 | 30.14 | 69.62 | 0 | 35.2 |
| haiku | sqlglot__pr8369 | 1 | RepeatedFormatError | False | empty_patch | False | 0/2 |  | 20 | 0.010933110000000003 | 120.7 | 47.45 | 73.14 | 0 |  |
| haiku | sqlglot__pr8762 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 11 | 0.004229075 | 27.9 | 18.44 | 9.38 | 0 | 80.6 |
| haiku | sqlglot__pr8769 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 6 | 0.002130625 | 75.5 | 11.54 | 63.86 | 0 | 47.1 |
| haiku | sqlglot__pr8825 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 6 | 0.0027742349999999995 | 29.2 | 11.35 | 17.77 | 0 | 54.6 |
| luna | sqlglot__pr8284 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 15 | 0.00822745 | 77.3 | 58.08 | 19.0 | 0 | 35.2 |
| luna | sqlglot__pr8369 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 11 | 0.0047594 | 55.4 | 34.12 | 21.14 | 0 | 36.4 |
| luna | sqlglot__pr8762 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 11 | 0.0040758700000000005 | 46.4 | 34.67 | 11.63 | 0 | 62.0 |
| luna | sqlglot__pr8769 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 9 | 0.002416825 | 85.5 | 28.52 | 56.94 | 0 | 48.1 |
| luna | sqlglot__pr8825 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 10 | 0.0027822100000000007 | 43.9 | 25.12 | 18.62 | 0 | 54.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 5 | 5 | 5 | 0 | 56 | 0.022262 | 308.5 | 236.1 |
| haiku | anthropic/claude-haiku-5-5 | 5 | 4 | 4 | 0 | 56 | 0.026867 | 353.2 | 217.5 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 4
- Max agent containers seen by the monitor: 6 (111 samples)
- Max 1-min load: 6.427734375; min available memory: 10612 MB; max container CPU: 210.78%; max container memory: 1.652GiB
- API retry log lines per condition: {'luna': 0, 'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

