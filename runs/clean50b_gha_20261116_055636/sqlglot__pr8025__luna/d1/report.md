# Round clean50b_gha_20261116_055636/sqlglot__pr8025__luna/d1

Finished 2026-11-16T06:04:55Z; wall time 135 s; total API cost $0.0058 (per provider: {'luna': 0.005811}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8025 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 13 | 0.005792314999999999 | 90.3 | 67.8 | 22.45 | 0 | 21.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 13 | 0.005792 | 90.3 | 21.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (26 samples)
- Max 1-min load: 1.4365234375; min available memory: 13855 MB; max container CPU: 203.57%; max container memory: 597.3MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

