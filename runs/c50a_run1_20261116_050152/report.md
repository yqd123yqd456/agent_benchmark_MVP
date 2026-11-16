# Round c50a_run1_20261116_050152

Finished 2026-11-16T05:16:28Z; wall time 706 s; total API cost $0.4540 (per provider: {'mini54': 0.392887, 'haiku': 0.026011, 'luna': 0.035123}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr7395 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 7 | 0.00252564 | 22.2 | 14.04 | 8.13 | 0 | 66.8 |
| haiku | sqlglot__pr7514 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 9 | 0.005181415 | 35.1 | 19.29 | 15.73 | 0 | 72.7 |
| haiku | sqlglot__pr7597 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 15 | 0.006597864999999999 | 150.6 | 34.68 | 115.75 | 0 | 60.8 |
| haiku | sqlglot__pr7680 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 22 | 0.009420759999999999 | 333.3 | 42.25 | 290.9 | 0 | 37.9 |
| haiku | sqlglot__pr7760 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 6 | 0.002218225 | 85.7 | 11.6 | 74.05 | 0 | 56.3 |
| luna | sqlglot__pr7395 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 12 | 0.0044284400000000005 | 65.0 | 48.87 | 16.01 | 0 | 52.3 |
| luna | sqlglot__pr7514 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 16 | 0.00594206 | 101.2 | 76.33 | 24.64 | 0 | 59.2 |
| luna | sqlglot__pr7597 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 15 | 0.012263865 | 125.5 | 103.91 | 21.4 | 0 | 70.2 |
| luna | sqlglot__pr7680 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 17 | 0.00821796 | 212.1 | 86.85 | 124.97 | 0 | 41.9 |
| luna | sqlglot__pr7760 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 12 | 0.0042522 | 69.9 | 48.49 | 21.22 | 0 | 68.0 |
| mini54 | sqlglot__pr7395 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 7 | 0.018126000000000003 | 24.0 | 16.65 | 7.31 | 0 | 75.4 |
| mini54 | sqlglot__pr7514 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 17 | 0.0800538 | 65.7 | 44.28 | 21.22 | 0 | 75.0 |
| mini54 | sqlglot__pr7597 | 1 | RepeatedFormatError | False | empty_patch | False | 0/1 |  | 26 | 0.12284235 | 105.8 | 59.02 | 46.38 | 0 |  |
| mini54 | sqlglot__pr7680 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 28 | 0.10894859999999999 | 109.4 | 67.29 | 41.62 | 0 | 65.4 |
| mini54 | sqlglot__pr7760 | 1 | Submitted | True | functional_fail | False | 1/2 | 0 | 23 | 0.06276090000000001 | 76.4 | 52.53 | 23.61 | 0 | 59.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 5 | 4 | 2 | 0 | 101 | 0.392732 | 381.3 | 275.5 |
| haiku | anthropic/claude-haiku-5-5 | 5 | 5 | 5 | 0 | 59 | 0.025944 | 626.9 | 294.5 |
| luna | openai/gpt-6-luna | 5 | 5 | 5 | 0 | 72 | 0.035105 | 573.7 | 291.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 3
- Max agent containers seen by the monitor: 5 (137 samples)
- Max 1-min load: 10.7265625; min available memory: 8397 MB; max container CPU: 207.94%; max container memory: 1.668GiB
- API retry log lines per condition: {'mini54': 2, 'haiku': 0, 'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

