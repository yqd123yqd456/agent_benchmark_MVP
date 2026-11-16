# Round clean50a_gha_20261116_053527/sqlglot__pr8938__mini54/d1

Finished 2026-11-16T05:43:34Z; wall time 85 s; total API cost $0.0428 (per provider: {'mini54': 0.042836}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr8938 | 1 | Submitted | True | fail_and_regression | False | 0/1 | 1 | 10 | 0.04268054999999999 | 30.6 | 24.0 | 6.53 | 0 | 36.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 10 | 0.042681 | 30.6 | 36.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (16 samples)
- Max 1-min load: 1.11962890625; min available memory: 13428 MB; max container CPU: 203.86%; max container memory: 1.072GiB
- API retry log lines per condition: {'mini54': 1}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

