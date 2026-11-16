# Round clean50b_gha_20261116_055636/sqlglot__pr8879__mini54/d1

Finished 2026-11-16T06:01:08Z; wall time 76 s; total API cost $0.0220 (per provider: {'mini54': 0.022044}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr8879 | 1 | Submitted | True | fail_and_regression | False | 2/4 | 15 | 10 | 0.021888599999999998 | 26.0 | 20.27 | 5.64 | 0 | 39.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 10 | 0.021889 | 26.0 | 39.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (14 samples)
- Max 1-min load: 1.9990234375; min available memory: 13428 MB; max container CPU: 204.24%; max container memory: 1.182GiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

