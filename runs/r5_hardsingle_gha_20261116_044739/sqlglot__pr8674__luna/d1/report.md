# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8674__luna/d1

Finished 2026-11-16T04:56:39Z; wall time 235 s; total API cost $0.0166 (per provider: {'luna': 0.016551}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8674 | 1 | Submitted | True | functional_fail | False | 3/4 | 0 | 28 | 0.016532740000000004 | 180.4 | 162.9 | 17.26 | 0 | 30.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 0 | 0 | 28 | 0.016533 | 180.4 | 30.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (46 samples)
- Max 1-min load: 1.73779296875; min available memory: 13561 MB; max container CPU: 205.11%; max container memory: 1014MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

