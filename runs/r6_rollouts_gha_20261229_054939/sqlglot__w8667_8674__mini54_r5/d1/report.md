# Round r6_rollouts_gha_20261229_054939/sqlglot__w8667_8674__mini54_r5/d1

Finished 2026-12-29T06:01:21Z; wall time 115 s; total API cost $0.2669 (per provider: {'mini54_r5': 0.266938}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r5 | sqlglot__w8667_8674 | 1 | Submitted | True | fail_and_regression | False | 2/12 | 7 | 31 | 0.26678234999999995 | 74.2 | 62.64 | 11.32 | 0 | 27.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r5 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 31 | 0.266782 | 74.2 | 27.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (22 samples)
- Max 1-min load: 1.74072265625; min available memory: 12833 MB; max container CPU: 398.43%; max container memory: 1.493GiB
- API retry log lines per condition: {'mini54_r5': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

