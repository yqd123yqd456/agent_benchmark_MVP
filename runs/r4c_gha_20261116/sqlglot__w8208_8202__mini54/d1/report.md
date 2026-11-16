# Round r4c_gha_20261116/sqlglot__w8208_8202__mini54/d1

Finished 2026-11-16T03:50:49Z; wall time 178 s; total API cost $0.1623 (per provider: {'mini54': 0.162332}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__w8208_8202 | 1 | Submitted | True | functional_fail | False | 1/5 | 0 | 29 | 0.16217715 | 124.3 | 72.82 | 51.16 | 0 | 31.8 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 0 | 0 | 29 | 0.162177 | 124.3 | 31.8 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (34 samples)
- Max 1-min load: 2.857421875; min available memory: 13331 MB; max container CPU: 397.93%; max container memory: 1.494GiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

