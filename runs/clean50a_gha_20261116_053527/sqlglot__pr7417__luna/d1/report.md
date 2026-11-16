# Round clean50a_gha_20261116_053527/sqlglot__pr7417__luna/d1

Finished 2026-11-16T05:40:35Z; wall time 106 s; total API cost $0.0066 (per provider: {'luna': 0.006612}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7417 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 15 | 0.006588170000000001 | 61.3 | 52.86 | 8.37 | 0 | 23.9 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 15 | 0.006588 | 61.3 | 23.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (20 samples)
- Max 1-min load: 1.36767578125; min available memory: 13460 MB; max container CPU: 211.12%; max container memory: 1.001GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

