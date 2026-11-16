# Round mini54_20261116_035644_a

Finished 2026-11-16T04:12:20Z; wall time 933 s; total API cost $1.5664 (per provider: {'mini54': 1.566361}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr6665 | 1 | Submitted | True | fail_and_regression | False | 0/1 | 1 | 28 | 0.1343385 | 94.5 | 62.41 | 31.74 | 0 | 50.0 |
| mini54 | sqlglot__pr7263 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 7 | 0.025307549999999998 | 21.1 | 13.64 | 7.39 | 0 | 50.3 |
| mini54 | sqlglot__pr7280 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 12 | 0.04678575 | 33.6 | 22.56 | 10.96 | 0 | 51.8 |
| mini54 | sqlglot__pr7630 | 1 | Submitted | True | fail_and_regression | False | 2/3 | 3 | 31 | 0.14326035 | 101.3 | 66.82 | 34.06 | 0 | 44.8 |
| mini54 | sqlglot__pr7729 | 1 | LimitsExceeded | False | empty_patch | False | 0/2 |  | 40 | 0.2428863 | 190.5 | 136.27 | 53.67 | 0 |  |
| mini54 | sqlglot__pr7990 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 37 | 0.16081770000000004 | 116.3 | 87.1 | 28.67 | 0 | 43.8 |
| mini54 | sqlglot__pr8007 | 1 | Submitted | True | regression | False | 1/1 | 2 | 23 | 0.1224657 | 70.5 | 41.99 | 28.23 | 0 | 39.1 |
| mini54 | sqlglot__pr8044 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 14 | 0.06155535 | 51.7 | 35.96 | 15.48 | 0 | 41.7 |
| mini54 | sqlglot__pr8284 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 10 | 0.052650150000000014 | 37.9 | 25.72 | 11.99 | 0 | 37.8 |
| mini54 | sqlglot__pr8321 | 1 | Submitted | True | functional_fail | False | 4/7 | 0 | 11 | 0.06123405 | 43.9 | 21.95 | 21.84 | 0 | 39.8 |
| mini54 | sqlglot__pr8588 | 1 | Submitted | True | functional_fail | False | 0/3 | 0 | 17 | 0.10374495 | 79.6 | 64.06 | 15.34 | 0 | 52.8 |
| mini54 | sqlglot__pr8632 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 8 | 0.0314691 | 27.7 | 17.58 | 10.05 | 0 | 56.8 |
| mini54 | sqlglot__pr8762 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 15 | 0.07903230000000001 | 58.1 | 40.16 | 17.74 | 0 | 50.8 |
| mini54 | sqlglot__pr8825 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 8 | 0.02316015 | 27.1 | 17.32 | 9.65 | 0 | 57.6 |
| mini54 | sqlglot__pr8952 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 12 | 0.04021229999999999 | 34.1 | 21.72 | 12.23 | 0 | 58.7 |
| mini54 | sqlglot__pr8972 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 28 | 0.13939485000000001 | 111.8 | 85.82 | 25.64 | 0 | 60.4 |
| mini54 | sqlglot__pr8995 | 1 | RepeatedFormatError | False | empty_patch | False | 0/2 |  | 14 | 0.06839220000000001 | 50.5 | 29.13 | 21.3 | 0 |  |
| mini54 | sqlglot__pr9088 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 10 | 0.0294984 | 30.8 | 17.8 | 12.88 | 0 | 63.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 18 | 16 | 6 | 0 | 325 | 1.566206 | 1181.0 | 799.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 4
- Max agent containers seen by the monitor: 12 (186 samples)
- Max 1-min load: 10.97802734375; min available memory: 11281 MB; max container CPU: 210.03%; max container memory: 1.395GiB
- API retry log lines per condition: {'mini54': 29}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

