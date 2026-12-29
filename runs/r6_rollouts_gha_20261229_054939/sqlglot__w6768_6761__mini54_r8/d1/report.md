# Round r6_rollouts_gha_20261229_054939/sqlglot__w6768_6761__mini54_r8/d1

Finished 2026-12-29T06:27:52Z; wall time 117 s; total API cost $0.1100 (per provider: {'mini54_r8': 0.10999}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r8 | sqlglot__w6768_6761 | 1 | Submitted | True | functional_fail | False | 0/4 | 0 | 24 | 0.10983509999999999 | 64.5 | 52.49 | 11.78 | 0 | 32.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54_r8 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 24 | 0.109835 | 64.5 | 32.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 0 (22 samples)
- Max 1-min load: 2.81591796875; min available memory: 13775 MB; max container CPU: 398.62%; max container memory: 1.085GiB
- API retry log lines per condition: {'mini54_r8': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

