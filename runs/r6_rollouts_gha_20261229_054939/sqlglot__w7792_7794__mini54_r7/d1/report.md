# Round r6_rollouts_gha_20261229_054939/sqlglot__w7792_7794__mini54_r7/d1

Finished 2026-12-29T06:07:55Z; wall time 187 s; total API cost $0.2295 (per provider: {'mini54_r7': 0.229459}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | sqlglot__w7792_7794 | 1 | Submitted | True | functional_fail | False | 0/8 | 0 | 45 | 0.22930350000000002 | 139.3 | 83.84 | 54.93 | 0 | 27.0 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 45 | 0.229304 | 139.3 | 27.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (36 samples)
- Max 1-min load: 2.17431640625; min available memory: 13670 MB; max container CPU: 397.44%; max container memory: 1.181GiB
- API retry log lines per condition: {'mini54_r7': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

