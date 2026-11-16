# Round c50a_run2_20261116_051718

Finished 2026-11-16T05:48:28Z; wall time 1483 s; total API cost $0.6597 (per provider: {'mini54': 0.522925, 'haiku': 0.069283, 'luna': 0.067471}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr6884 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 9 | 0.004011175 | 30.7 | 19.41 | 11.25 | 0 | 61.1 |
| haiku | sqlglot__pr6928 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 7 | 0.0028977250000000003 | 27.0 | 12.45 | 14.51 | 0 | 59.0 |
| haiku | sqlglot__pr7314 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 7 | 0.0018851199999999997 | 17.9 | 10.19 | 7.71 | 0 | 61.3 |
| haiku | sqlglot__pr7394 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 10 | 0.004012330000000001 | 41.0 | 23.72 | 17.22 | 0 | 45.3 |
| haiku | sqlglot__pr7778 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 7 | 0.00280414 | 21.3 | 14.38 | 6.87 | 0 | 55.9 |
| haiku | sqlglot__pr7786 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 11 | 0.00606949 | 41.4 | 23.74 | 17.58 | 0 | 44.4 |
| haiku | sqlglot__pr8267 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 4 | 0.001609775 | 13.2 | 7.32 | 5.81 | 0 | 46.5 |
| haiku | sqlglot__pr8733 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 16 | 0.012960345000000002 | 149.0 | 59.04 | 89.74 | 0 | 59.6 |
| haiku | sqlglot__pr8843 | 1 | Submitted | True | functional_fail | False | 1/2 | 0 | 14 | 0.02781799 | 188.8 | 153.93 | 34.75 | 0 | 89.7 |
| haiku | sqlglot__pr8938 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 10 | 0.005148229999999999 | 44.9 | 20.73 | 24.1 | 0 | 94.5 |
| luna | sqlglot__pr6884 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 17 | 0.006691890000000001 | 88.8 | 66.77 | 21.81 | 0 | 51.2 |
| luna | sqlglot__pr6928 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 12 | 0.0034825499999999996 | 49.8 | 37.53 | 12.19 | 0 | 48.2 |
| luna | sqlglot__pr7314 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 9 | 0.0031713649999999998 | 51.5 | 35.46 | 15.95 | 0 | 59.7 |
| luna | sqlglot__pr7394 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 13 | 0.0055382999999999995 | 68.4 | 53.15 | 15.07 | 0 | 37.5 |
| luna | sqlglot__pr7778 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 12 | 0.004266755 | 54.6 | 38.84 | 15.6 | 0 | 40.2 |
| luna | sqlglot__pr7786 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 12 | 0.00478438 | 48.3 | 37.62 | 10.61 | 0 | 35.5 |
| luna | sqlglot__pr8267 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 8 | 0.002499475 | 32.2 | 23.4 | 8.75 | 0 | 45.6 |
| luna | sqlglot__pr8733 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 24 | 0.01716867 | 188.1 | 130.3 | 57.5 | 0 | 54.8 |
| luna | sqlglot__pr8843 | 1 | Submitted | True | functional_fail | False | 1/2 | 0 | 21 | 0.0146242 | 763.6 | 743.43 | 19.96 | 0 | 56.3 |
| luna | sqlglot__pr8938 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 13 | 0.00522506 | 59.1 | 44.39 | 14.57 | 0 | 62.7 |
| mini54 | sqlglot__pr6884 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 12 | 0.03493635 | 42.5 | 24.15 | 18.2 | 0 | 57.3 |
| mini54 | sqlglot__pr6928 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 7 | 0.0173733 | 25.3 | 13.75 | 11.41 | 0 | 59.8 |
| mini54 | sqlglot__pr7314 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 9 | 0.025257 | 28.7 | 19.48 | 9.13 | 0 | 63.1 |
| mini54 | sqlglot__pr7394 | 1 | Submitted | True | regression | False | 1/1 | 1 | 28 | 0.10129365 | 100.6 | 65.61 | 34.65 | 0 | 48.3 |
| mini54 | sqlglot__pr7778 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 29 | 0.11216685 | 103.4 | 66.02 | 36.99 | 0 | 56.4 |
| mini54 | sqlglot__pr7786 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 8 | 0.02212695 | 36.1 | 18.69 | 17.3 | 0 | 53.3 |
| mini54 | sqlglot__pr8267 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 9 | 0.012130949999999998 | 22.0 | 14.49 | 7.47 | 0 | 55.1 |
| mini54 | sqlglot__pr8733 | 1 | Submitted | True | fail_and_regression | False | 0/1 | 3 | 25 | 0.09179955 | 99.0 | 72.39 | 26.27 | 0 | 75.0 |
| mini54 | sqlglot__pr8843 | 1 | Submitted | True | functional_fail | False | 0/2 | 0 | 13 | 0.04751835000000001 | 58.3 | 32.61 | 25.5 | 0 | 83.8 |
| mini54 | sqlglot__pr8938 | 1 | Submitted | True | fail_and_regression | False | 0/1 | 1 | 19 | 0.05816700000000001 | 77.1 | 47.14 | 29.64 | 0 | 78.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 10 | 10 | 6 | 0 | 159 | 0.52277 | 593.0 | 630.3 |
| haiku | anthropic/claude-haiku-5-5 | 10 | 10 | 9 | 0 | 95 | 0.069216 | 575.2 | 617.3 |
| luna | openai/gpt-6-luna | 10 | 10 | 9 | 0 | 141 | 0.067453 | 1404.4 | 491.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 3
- Max agent containers seen by the monitor: 7 (293 samples)
- Max 1-min load: 10.435546875; min available memory: 10764 MB; max container CPU: 207.77%; max container memory: 1.647GiB
- API retry log lines per condition: {'mini54': 4, 'haiku': 0, 'luna': 1}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

