# Round r6_rollouts_gha_20261229_054939/sqlglot__w6768_6761__mini54_r4/d1

Finished 2026-12-29T06:18:55Z; wall time 988 s; total API cost $0.1238 (per provider: {'mini54_r4': 0.123806}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | sqlglot__w6768_6761 | 1 | Submitted | True | eval_timeout | False | 0/4 |  | 27 | 0.12365084999999996 | 75.3 | 56.0 | 18.98 | 0 | 900.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r4 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 27 | 0.123651 | 75.3 | 900.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (196 samples)
- Max 1-min load: 3.75146484375; min available memory: 13793 MB; max container CPU: 397.23%; max container memory: 1.108GiB
- API retry log lines per condition: {'mini54_r4': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

