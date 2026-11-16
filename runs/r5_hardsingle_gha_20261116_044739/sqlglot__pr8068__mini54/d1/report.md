# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8068__mini54/d1

Finished 2026-11-16T04:56:04Z; wall time 74 s; total API cost $0.0571 (per provider: {'mini54': 0.057119}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr8068 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 13 | 0.056963400000000004 | 36.3 | 30.63 | 5.57 | 0 | 21.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 1 | 0 | 13 | 0.056963 | 36.3 | 21.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (14 samples)
- Max 1-min load: 1.09521484375; min available memory: 14025 MB; max container CPU: 208.04%; max container memory: 541.7MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

