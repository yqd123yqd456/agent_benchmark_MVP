# Round r4c_gha_20261116/sqlglot__w8795_8694__mini54/d1

Finished 2026-11-16T04:12:14Z; wall time 115 s; total API cost $0.1443 (per provider: {'mini54': 0.144306}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__w8795_8694 | 1 | Submitted | True | functional_fail | False | 1/7 | 0 | 24 | 0.1441506 | 63.8 | 53.86 | 9.79 | 0 | 31.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 24 | 0.144151 | 63.8 | 31.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (22 samples)
- Max 1-min load: 4.0205078125; min available memory: 12600 MB; max container CPU: 398.59%; max container memory: 1.943GiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

