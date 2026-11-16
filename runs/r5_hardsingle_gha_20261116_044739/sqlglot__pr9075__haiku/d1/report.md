# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr9075__haiku/d1

Finished 2026-11-16T04:56:41Z; wall time 185 s; total API cost $0.0147 (per provider: {'haiku': 0.014731}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr9075 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 15 | 0.01466398 | 133.3 | 67.65 | 65.55 | 0 | 38.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 15 | 0.014664 | 133.3 | 38.1 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (36 samples)
- Max 1-min load: 1.93505859375; min available memory: 12634 MB; max container CPU: 204.67%; max container memory: 1.662GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

