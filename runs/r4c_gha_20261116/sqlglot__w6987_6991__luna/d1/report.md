# Round r4c_gha_20261116/sqlglot__w6987_6991__luna/d1

Finished 2026-11-16T03:49:33Z; wall time 147 s; total API cost $0.0107 (per provider: {'luna': 0.010685}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__w6987_6991 | 1 | Submitted | True | resolved | True | 4/4 | 0 | 16 | 0.01066089 | 108.8 | 76.51 | 32.17 | 0 | 18.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 16 | 0.010661 | 108.8 | 18.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (28 samples)
- Max 1-min load: 1.9609375; min available memory: 13271 MB; max container CPU: 397.43%; max container memory: 1.187GiB
- API retry log lines per condition: {'luna': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

