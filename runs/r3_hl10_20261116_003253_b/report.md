# Round r3_hl10_20261116_003253_b

Finished 2026-11-16T00:56:38Z; wall time 652 s; total API cost $0.0465 (per provider: {'luna': 0.027436, 'haiku': 0.019025}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8260 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 6 | 0.0022373749999999998 | 18.9 | 12.77 | 6.05 | 0 | 58.6 |
| haiku | sqlglot__pr8632 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 7 | 0.00427397 | 43.0 | 18.39 | 24.53 | 0 | 46.4 |
| haiku | sqlglot__pr8905 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 9 | 0.005092355 | 47.0 | 24.72 | 22.16 | 0 | 54.7 |
| haiku | sqlglot__pr8952 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 7 | 0.002479355 | 26.7 | 13.01 | 13.6 | 0 | 56.1 |
| haiku | sqlglot__pr8994 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 10 | 0.004874594999999999 | 177.6 | 24.27 | 153.28 | 0 | 56.2 |
| luna | sqlglot__pr8260 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 14 | 0.006300810000000001 | 65.3 | 44.79 | 20.29 | 0 | 63.6 |
| luna | sqlglot__pr8632 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 15 | 0.00822444 | 78.2 | 58.48 | 19.58 | 0 | 45.7 |
| luna | sqlglot__pr8905 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 12 | 0.004602095 | 64.8 | 41.55 | 23.05 | 0 | 54.9 |
| luna | sqlglot__pr8952 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 10 | 0.0032283649999999995 | 44.0 | 30.82 | 13.06 | 0 | 55.7 |
| luna | sqlglot__pr8994 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 14 | 0.005061625 | 130.8 | 43.71 | 86.96 | 0 | 62.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 5 | 5 | 4 | 0 | 65 | 0.027417 | 383.1 | 282.6 |
| haiku | anthropic/claude-haiku-5-5 | 5 | 5 | 5 | 0 | 39 | 0.018958 | 313.2 | 272.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 4
- Max agent containers seen by the monitor: 6 (127 samples)
- Max 1-min load: 8.5673828125; min available memory: 11278 MB; max container CPU: 210.44%; max container memory: 1.287GiB
- API retry log lines per condition: {'luna': 0, 'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

