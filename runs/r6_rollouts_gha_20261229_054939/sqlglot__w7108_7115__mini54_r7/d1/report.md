# Round r6_rollouts_gha_20261229_054939/sqlglot__w7108_7115__mini54_r7/d1

Finished 2026-12-29T06:07:17Z; wall time 96 s; total API cost $0.1035 (per provider: {'mini54_r7': 0.103516}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | sqlglot__w7108_7115 | 1 | Submitted | True | functional_fail | False | 1/8 | 0 | 18 | 0.10336095000000001 | 52.0 | 40.55 | 11.26 | 0 | 24.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r7 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 18 | 0.103361 | 52.0 | 24.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (18 samples)
- Max 1-min load: 2.84375; min available memory: 13721 MB; max container CPU: 397.61%; max container memory: 916.6MiB
- API retry log lines per condition: {'mini54_r7': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

