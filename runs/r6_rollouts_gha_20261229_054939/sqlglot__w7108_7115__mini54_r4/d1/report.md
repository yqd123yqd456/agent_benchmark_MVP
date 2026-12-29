# Round r6_rollouts_gha_20261229_054939/sqlglot__w7108_7115__mini54_r4/d1

Finished 2026-12-29T06:01:45Z; wall time 115 s; total API cost $0.1354 (per provider: {'mini54_r4': 0.135353}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | sqlglot__w7108_7115 | 1 | Submitted | True | fail_and_regression | False | 1/8 | 1 | 21 | 0.13519725000000002 | 75.8 | 61.17 | 14.46 | 0 | 26.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 21 | 0.135197 | 75.8 | 26.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (22 samples)
- Max 1-min load: 2.73388671875; min available memory: 13407 MB; max container CPU: 397.51%; max container memory: 1.165GiB
- API retry log lines per condition: {'mini54_r4': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

