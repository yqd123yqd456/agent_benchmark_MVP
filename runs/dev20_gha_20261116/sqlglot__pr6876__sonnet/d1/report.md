# Round dev20_gha_20261116/sqlglot__pr6876__sonnet/d1

Finished 2026-11-16T01:46:35Z; wall time 95 s; total API cost $0.1035 (per provider: {'sonnet': 0.10346}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sonnet | sqlglot__pr6876 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 12 | 0.1021201 | 54.4 | 42.2 | 12.17 | 0 | 24.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| sonnet | anthropic/claude-sonnet-5-5 | 1 | 1 | 1 | 0 | 12 | 0.10212 | 54.4 | 24.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (18 samples)
- Max 1-min load: 1.1767578125; min available memory: 13946 MB; max container CPU: 204.01%; max container memory: 679.1MiB
- API retry log lines per condition: {'sonnet': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

