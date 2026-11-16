# Round r4c_gha_20261116/sqlglot__w8679_8682__luna/d1

Finished 2026-11-16T04:05:07Z; wall time 487 s; total API cost $0.0620 (per provider: {'luna': 0.062045}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__w8679_8682 | 1 | Submitted | True | resolved | True | 8/8 | 0 | 51 | 0.062021244999999996 | 418.4 | 374.25 | 43.45 | 0 | 41.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 51 | 0.062021 | 418.4 | 41.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (96 samples)
- Max 1-min load: 3.83984375; min available memory: 12726 MB; max container CPU: 394.94%; max container memory: 2.23GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

