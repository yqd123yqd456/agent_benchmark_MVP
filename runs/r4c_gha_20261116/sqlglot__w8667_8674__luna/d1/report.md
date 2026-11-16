# Round r4c_gha_20261116/sqlglot__w8667_8674__luna/d1

Finished 2026-11-16T03:57:55Z; wall time 599 s; total API cost $0.0628 (per provider: {'luna': 0.06276}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__w8667_8674 | 1 | Submitted | True | regression | False | 12/12 | 1 | 60 | 0.06274128999999999 | 540.3 | 379.36 | 160.15 | 0 | 38.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 0 | 0 | 60 | 0.062741 | 540.3 | 38.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (119 samples)
- Max 1-min load: 4.2314453125; min available memory: 13167 MB; max container CPU: 396.24%; max container memory: 1.677GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

