# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr7069__luna/d1

Finished 2026-11-16T04:56:13Z; wall time 176 s; total API cost $0.0095 (per provider: {'luna': 0.009477}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr7069 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 20 | 0.009459094999999999 | 118.6 | 103.73 | 14.75 | 0 | 31.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 20 | 0.009459 | 118.6 | 31.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (34 samples)
- Max 1-min load: 0.9677734375; min available memory: 14298 MB; max container CPU: 204.08%; max container memory: 609MiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

