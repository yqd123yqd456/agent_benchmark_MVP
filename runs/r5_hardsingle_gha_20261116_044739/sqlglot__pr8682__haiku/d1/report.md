# Round r5_hardsingle_gha_20261116_044739/sqlglot__pr8682__haiku/d1

Finished 2026-11-16T04:57:16Z; wall time 175 s; total API cost $0.0167 (per provider: {'haiku': 0.016664}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8682 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 17 | 0.01659681 | 125.9 | 70.3 | 55.55 | 0 | 32.2 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 1 | 1 | 1 | 0 | 17 | 0.016597 | 125.9 | 32.2 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (34 samples)
- Max 1-min load: 1.931640625; min available memory: 12980 MB; max container CPU: 205.61%; max container memory: 1.339GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

