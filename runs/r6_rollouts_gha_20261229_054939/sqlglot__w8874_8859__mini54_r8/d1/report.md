# Round r6_rollouts_gha_20261229_054939/sqlglot__w8874_8859__mini54_r8/d1

Finished 2026-12-29T06:14:58Z; wall time 197 s; total API cost $0.1669 (per provider: {'mini54_r8': 0.166855}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r8 | sqlglot__w8874_8859 | 1 | Submitted | True | functional_fail | False | 1/5 | 0 | 32 | 0.16669935000000002 | 130.1 | 60.62 | 69.22 | 0 | 42.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r8 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 32 | 0.166699 | 130.1 | 42.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (38 samples)
- Max 1-min load: 4.15576171875; min available memory: 12664 MB; max container CPU: 395.57%; max container memory: 1.924GiB
- API retry log lines per condition: {'mini54_r8': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

