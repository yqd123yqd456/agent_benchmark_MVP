# Round clean50a_gha_20261116_053527/sqlglot__pr7136__mini54/d1

Finished 2026-11-16T05:42:13Z; wall time 85 s; total API cost $0.0695 (per provider: {'mini54': 0.069521}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7136 | 1 | Submitted | True | functional_fail | False | 1/2 | 0 | 16 | 0.06936585000000002 | 44.2 | 36.04 | 7.86 | 0 | 23.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 16 | 0.069366 | 44.2 | 23.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (16 samples)
- Max 1-min load: 1.3798828125; min available memory: 13910 MB; max container CPU: 207.85%; max container memory: 735.1MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

