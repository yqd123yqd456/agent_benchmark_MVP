# Round r4c_gha_20261116/sqlglot__w6650_6671__luna/d1

Finished 2026-11-16T03:58:20Z; wall time 427 s; total API cost $0.0458 (per provider: {'luna': 0.045792}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__w6650_6671 | 1 | Submitted | True | functional_fail | False | 3/4 | 0 | 48 | 0.045773219999999996 | 383.4 | 334.41 | 48.33 | 0 | 27.7 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 0 | 0 | 48 | 0.045773 | 383.4 | 27.7 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (84 samples)
- Max 1-min load: 2.20556640625; min available memory: 13965 MB; max container CPU: 398.26%; max container memory: 940.7MiB
- API retry log lines per condition: {'luna': 2}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

