# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr7069__mini54/d1

Finished 2026-11-16T04:53:15Z; wall time 107 s; total API cost $0.0696 (per provider: {'mini54': 0.069635}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7069 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 19 | 0.06948015 | 49.2 | 37.79 | 11.28 | 0 | 33.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 1 | 0 | 19 | 0.06948 | 49.2 | 33.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (20 samples)
- Max 1-min load: 2.43115234375; min available memory: 13618 MB; max container CPU: 203.41%; max container memory: 1.025GiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

