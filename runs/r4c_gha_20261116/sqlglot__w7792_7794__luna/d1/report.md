# Round r4c_gha_20261116/sqlglot__w7792_7794__luna/d1

Finished 2026-11-16T03:55:01Z; wall time 477 s; total API cost $0.0584 (per provider: {'luna': 0.058387}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__w7792_7794 | 1 | Submitted | True | resolved | True | 8/8 | 0 | 51 | 0.05836829 | 440.5 | 368.49 | 71.5 | 0 | 17.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 51 | 0.058368 | 440.5 | 17.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (94 samples)
- Max 1-min load: 1.626953125; min available memory: 13320 MB; max container CPU: 397.21%; max container memory: 1.36GiB
- API retry log lines per condition: {'luna': 6}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

