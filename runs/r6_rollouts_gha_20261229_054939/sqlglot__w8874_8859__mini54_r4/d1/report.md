# Round r6_rollouts_gha_20261229_054939/sqlglot__w8874_8859__mini54_r4/d1

Finished 2026-12-29T06:04:35Z; wall time 187 s; total API cost $0.3312 (per provider: {'mini54_r4': 0.331208}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | sqlglot__w8874_8859 | 1 | Submitted | True | fail_and_regression | False | 1/5 | 6 | 47 | 0.33105240000000014 | 118.7 | 86.57 | 31.65 | 0 | 45.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 47 | 0.331052 | 118.7 | 45.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (36 samples)
- Max 1-min load: 4.0771484375; min available memory: 12911 MB; max container CPU: 394.45%; max container memory: 1.89GiB
- API retry log lines per condition: {'mini54_r4': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

