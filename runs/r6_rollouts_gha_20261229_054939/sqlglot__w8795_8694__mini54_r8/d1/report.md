# Round r6_rollouts_gha_20261229_054939/sqlglot__w8795_8694__mini54_r8/d1

Finished 2026-12-29T06:08:42Z; wall time 95 s; total API cost $0.0989 (per provider: {'mini54_r8': 0.098942}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r8 | sqlglot__w8795_8694 | 1 | Submitted | True | functional_fail | False | 0/7 | 0 | 31 | 0.09878684999999998 | 52.8 | 42.86 | 9.75 | 0 | 28.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r8 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 31 | 0.098787 | 52.8 | 28.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (18 samples)
- Max 1-min load: 3.1513671875; min available memory: 12971 MB; max container CPU: 397.65%; max container memory: 1.531GiB
- API retry log lines per condition: {'mini54_r8': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

