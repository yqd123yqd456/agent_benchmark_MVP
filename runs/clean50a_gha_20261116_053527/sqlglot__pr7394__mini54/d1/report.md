# Round clean50a_gha_20261116_053527/sqlglot__pr7394__mini54/d1

Finished 2026-11-16T05:41:19Z; wall time 127 s; total API cost $0.0527 (per provider: {'mini54': 0.052684}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7394 | 1 | Submitted | True | functional_fail | False | 0/1 | 0 | 23 | 0.05252909999999999 | 66.2 | 51.97 | 14.09 | 0 | 33.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 23 | 0.052529 | 66.2 | 33.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (24 samples)
- Max 1-min load: 1.4794921875; min available memory: 13548 MB; max container CPU: 201.98%; max container memory: 1.054GiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

