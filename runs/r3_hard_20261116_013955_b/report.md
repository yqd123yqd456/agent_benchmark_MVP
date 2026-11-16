# Round r3_hard_20261116_013955_b

Finished 2026-11-16T01:47:37Z; wall time 315 s; total API cost $0.0527 (per provider: {'luna': 0.02534, 'haiku': 0.027367}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr7649 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 18 | 0.012382514999999998 | 156.2 | 65.23 | 90.85 | 0 | 35.4 |
| haiku | sqlglot__pr8044 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 17 | 0.014917034999999999 | 83.2 | 71.61 | 11.52 | 0 | 41.5 |
| luna | sqlglot__pr7649 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 18 | 0.011035215000000001 | 146.8 | 129.66 | 16.96 | 0 | 35.9 |
| luna | sqlglot__pr8044 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 26 | 0.01428605 | 183.1 | 163.09 | 19.72 | 0 | 37.4 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 2 | 2 | 2 | 0 | 44 | 0.025321 | 329.9 | 73.3 |
| haiku | anthropic/claude-haiku-5-5 | 2 | 2 | 2 | 0 | 35 | 0.0273 | 239.4 | 76.9 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 4
- Max agent containers seen by the monitor: 4 (59 samples)
- Max 1-min load: 4.38037109375; min available memory: 11953 MB; max container CPU: 207.72%; max container memory: 1.659GiB
- API retry log lines per condition: {'luna': 0, 'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

