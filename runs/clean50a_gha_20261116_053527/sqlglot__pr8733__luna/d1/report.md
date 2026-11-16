# Round clean50a_gha_20261116_053527/sqlglot__pr8733__luna/d1

Finished 2026-11-16T05:51:56Z; wall time 767 s; total API cost $0.0138 (per provider: {'luna': 0.013822}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | sqlglot__pr8733 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 20 | 0.013796224999999997 | 715.0 | 704.77 | 10.1 | 0 | 35.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 1 | 1 | 1 | 0 | 20 | 0.013796 | 715.0 | 35.4 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 1
- Max agent containers seen by the monitor: 1 (152 samples)
- Max 1-min load: 2.12255859375; min available memory: 13858 MB; max container CPU: 206.77%; max container memory: 1023MiB
- API retry log lines per condition: {'luna': 1}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

