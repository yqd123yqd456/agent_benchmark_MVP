# Round r6_rollouts_gha_20261229_054939/sqlglot__w8874_8859__mini54_r3/d1

Finished 2026-12-29T06:01:27Z; wall time 176 s; total API cost $0.1835 (per provider: {'mini54_r3': 0.183454}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r3 | sqlglot__w8874_8859 | 1 | Submitted | True | fail_and_regression | False | 1/5 | 103 | 22 | 0.18329849999999995 | 66.0 | 50.12 | 15.67 | 0 | 86.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r3 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 22 | 0.183298 | 66.0 | 86.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (34 samples)
- Max 1-min load: 4.1083984375; min available memory: 13262 MB; max container CPU: 396.34%; max container memory: 1.72GiB
- API retry log lines per condition: {'mini54_r3': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

