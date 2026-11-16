# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr7584__mini54/d1

Finished 2026-11-16T05:06:46Z; wall time 745 s; total API cost $0.1172 (per provider: {'mini54': 0.117222}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7584 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 28 | 0.11706630000000003 | 701.2 | 679.86 | 21.1 | 0 | 22.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 28 | 0.117066 | 701.2 | 22.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (148 samples)
- Max 1-min load: 1.220703125; min available memory: 13939 MB; max container CPU: 202.39%; max container memory: 579.1MiB
- API retry log lines per condition: {'mini54': 1}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

