# Round r6_rollouts_gha_20261229_054939/sqlglot__w7792_7794__mini54_r4/d1

Finished 2026-12-29T06:00:48Z; wall time 87 s; total API cost $0.1234 (per provider: {'mini54_r4': 0.123357}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | sqlglot__w7792_7794 | 1 | RepeatedFormatError | False | empty_patch | False | 0/8 |  | 21 | 0.12320174999999997 | 59.6 | 52.43 | 6.97 | 0 |  |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | openai/gpt-5.4-mini | 1 | 0 | 0 | 0 | 21 | 0.123202 | 59.6 | 0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (16 samples)
- Max 1-min load: 2.298828125; min available memory: 14590 MB; max container CPU: 69.55%; max container memory: 42.39MiB
- API retry log lines per condition: {'mini54_r4': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

