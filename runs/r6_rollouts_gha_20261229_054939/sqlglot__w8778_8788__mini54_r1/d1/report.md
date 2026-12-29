# Round r6_rollouts_gha_20261229_054939/sqlglot__w8778_8788__mini54_r1/d1

Finished 2026-12-29T06:01:20Z; wall time 427 s; total API cost $0.1818 (per provider: {'mini54_r1': 0.181845}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r1 | sqlglot__w8778_8788 | 1 | Submitted | True | functional_fail | False | 0/13 | 0 | 26 | 0.18168944999999995 | 225.8 | 36.58 | 189.0 | 1 | 184.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r1 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 26 | 0.181689 | 225.8 | 184.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (84 samples)
- Max 1-min load: 3.7099609375; min available memory: 8758 MB; max container CPU: 397.68%; max container memory: 6GiB
- API retry log lines per condition: {'mini54_r1': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

