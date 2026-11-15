# Round r2_codespace_20261115_222042

Finished 2026-11-15T22:34:48Z; wall time 846 s; total API cost $0.0342 (per provider: {'openai': 0.016787, 'anthropic': 0.017406}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8007 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 16 | 0.01175799 | 489.0 | 117.4 |
| haiku | sqlglot__pr9088 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 15 | 0.005581404999999999 | 673.8 | 140.1 |
| luna | sqlglot__pr8007 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 25 | 0.01302748 | 180.0 | 150.3 |
| luna | sqlglot__pr9088 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 11 | 0.0037408499999999996 | 38.2 | 221.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 2 | 2 | 2 | 0 | 36 | 0.016768 | 218.2 | 371.6 |
| haiku | anthropic/claude-haiku-5-5 | 2 | 2 | 2 | 0 | 31 | 0.017339 | 1162.8 | 257.5 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 4
- Max agent containers seen by the monitor: 4 (166 samples)
- Max 1-min load: 6.95703125; min available memory: 8310 MB; max container CPU: 392.16%; max container memory: 2.762GiB
- API retry log lines per condition: {'luna': 0, 'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

