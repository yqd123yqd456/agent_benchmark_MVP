# Round r6_rollouts_gha_20261229_054939/sqlglot__w8795_8694__mini54_r3/d1

Finished 2026-12-29T05:59:24Z; wall time 105 s; total API cost $0.2945 (per provider: {'mini54_r3': 0.294453}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r3 | sqlglot__w8795_8694 | 1 | Submitted | True | functional_fail | False | 0/7 | 0 | 30 | 0.2942979 | 58.5 | 48.47 | 9.78 | 0 | 27.5 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r3 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 30 | 0.294298 | 58.5 | 27.5 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (20 samples)
- Max 1-min load: 2.5859375; min available memory: 12294 MB; max container CPU: 399.25%; max container memory: 1.869GiB
- API retry log lines per condition: {'mini54_r3': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

