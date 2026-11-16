# Round r4c_gha_20261116/sqlglot__w8874_8859__mini54/d1

Finished 2026-11-16T03:49:41Z; wall time 146 s; total API cost $0.1865 (per provider: {'mini54': 0.18645}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__w8874_8859 | 1 | Submitted | True | functional_fail | False | 2/5 | 0 | 33 | 0.1862952 | 98.2 | 80.53 | 17.48 | 0 | 25.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 33 | 0.186295 | 98.2 | 25.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (28 samples)
- Max 1-min load: 3.0048828125; min available memory: 12552 MB; max container CPU: 395.87%; max container memory: 1.933GiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

