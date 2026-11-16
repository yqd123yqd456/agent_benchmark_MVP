# Round clean50a_gha_20261116_053527/sqlglot__pr7760__mini54/d1

Finished 2026-11-16T05:45:18Z; wall time 126 s; total API cost $0.0890 (per provider: {'mini54': 0.08896}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | sqlglot__pr7760 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 19 | 0.08880525 | 71.4 | 55.49 | 15.69 | 0 | 33.6 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 1 | 1 | 1 | 0 | 19 | 0.088805 | 71.4 | 33.6 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (24 samples)
- Max 1-min load: 1.845703125; min available memory: 14205 MB; max container CPU: 202.58%; max container memory: 616.3MiB
- API retry log lines per condition: {'mini54': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

