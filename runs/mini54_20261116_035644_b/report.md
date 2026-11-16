# Round mini54_20261116_035644_b

Finished 2026-11-16T04:09:38Z; wall time 772 s; total API cost $1.5125 (per provider: {'mini54': 1.512539}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr6876 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 25 | 0.08388719999999998 | 66.3 | 47.74 | 18.26 | 0 | 50.8 |
| mini54 | sqlglot__pr7549 | 1 | LimitsExceeded | False | empty_patch | False | 0/1 |  | 40 | 0.22560165000000004 | 129.7 | 91.54 | 37.64 | 0 |  |
| mini54 | sqlglot__pr7631 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 8 | 0.022419599999999998 | 21.9 | 14.53 | 7.35 | 0 | 44.8 |
| mini54 | sqlglot__pr7649 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 13 | 0.07312995 | 76.7 | 35.61 | 40.91 | 0 | 43.3 |
| mini54 | sqlglot__pr7690 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 17 | 0.0941907 | 63.2 | 41.38 | 21.61 | 0 | 46.3 |
| mini54 | sqlglot__pr7796 | 1 | LimitsExceeded | False | empty_patch | False | 0/1 |  | 40 | 0.20253900000000002 | 174.0 | 120.94 | 52.48 | 0 |  |
| mini54 | sqlglot__pr8026 | 1 | Submitted | True | fail_and_regression | False | 0/85 | 25 | 23 | 0.11950875 | 98.5 | 73.95 | 24.28 | 0 | 22.0 |
| mini54 | sqlglot__pr8260 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 9 | 0.05519775000000001 | 29.4 | 17.54 | 11.73 | 0 | 37.6 |
| mini54 | sqlglot__pr8369 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 16 | 0.0544878 | 56.7 | 44.02 | 12.54 | 0 | 36.7 |
| mini54 | sqlglot__pr8389 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 8 | 0.02958585 | 35.4 | 22.18 | 13.12 | 0 | 36.5 |
| mini54 | sqlglot__pr8395 | 1 | RepeatedFormatError | False | empty_patch | False | 0/2 |  | 40 | 0.20372025000000002 | 151.5 | 87.65 | 63.46 | 0 |  |
| mini54 | sqlglot__pr8596 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 13 | 0.04354005 | 50.9 | 29.34 | 21.4 | 0 | 50.0 |
| mini54 | sqlglot__pr8769 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 6 | 0.013354800000000002 | 28.3 | 9.52 | 18.75 | 0 | 50.2 |
| mini54 | sqlglot__pr8896 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 20 | 0.11657159999999997 | 98.1 | 65.8 | 32.01 | 0 | 55.1 |
| mini54 | sqlglot__pr8905 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 7 | 0.0373173 | 25.1 | 16.61 | 8.39 | 0 | 54.5 |
| mini54 | sqlglot__pr8978 | 1 | Submitted | True | functional_fail | False | 0/3 | 0 | 21 | 0.10375664999999999 | 68.7 | 54.07 | 14.42 | 0 | 57.2 |
| mini54 | sqlglot__pr8994 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 11 | 0.0335751 | 44.0 | 21.13 | 22.83 | 0 | 56.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 17 | 14 | 6 | 0 | 317 | 1.512384 | 1218.4 | 641.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 4
- Max agent containers seen by the monitor: 10 (153 samples)
- Max 1-min load: 5.79638671875; min available memory: 12981 MB; max container CPU: 211.28%; max container memory: 1.178GiB
- API retry log lines per condition: {'mini54': 31}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

