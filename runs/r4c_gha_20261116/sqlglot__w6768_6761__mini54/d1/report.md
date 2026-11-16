# Round r4c_gha_20261116/sqlglot__w6768_6761__mini54/d1

Finished 2026-11-16T04:04:28Z; wall time 1017 s; total API cost $0.1329 (per provider: {'mini54': 0.132867}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__w6768_6761 | 1 | Submitted | True | eval_timeout | False | 0/4 |  | 27 | 0.13271175 | 96.6 | 73.93 | 22.44 | 0 | 900.3 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 27 | 0.132712 | 96.6 | 900.3 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (202 samples)
- Max 1-min load: 3.06298828125; min available memory: 13874 MB; max container CPU: 398.53%; max container memory: 1.016GiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

