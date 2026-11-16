# Round r3_haiku_runtime_v2_20261115_235111

Finished 2026-11-15T23:58:38Z; wall time 447 s; total API cost $0.0208 (per provider: {'anthropic': 0.020836}).

## Final result per model and task

| condition | instance_id | attempt | exit_status | submitted_patch | category | resolved | f2p | p2p_not_passed | api_calls | cost_usd | agent_seconds | model_query_seconds | tool_seconds | command_timeouts | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | sqlglot__pr8007 | 1 | Submitted | True | resolved | True | 1/1 | 0 | 26 | 0.017281750000000002 | 130.2 | 68.21 | 61.79 | 0 | 154.9 |
| haiku | sqlglot__pr9088 | 1 | Submitted | True | resolved | True | 2/2 | 0 | 8 | 0.00348709 | 63.1 | 18.76 | 44.31 | 0 | 213.1 |

## Per model

| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |
|---|---|---|---|---|---|---|---|---|---|
| haiku | anthropic/claude-haiku-5-5 | 2 | 2 | 2 | 0 | 34 | 0.020769 | 193.3 | 368.0 |

## Concurrency and resources (measured)

- Max concurrent agents (from per-task start/end times): 2
- Max agent containers seen by the monitor: 2 (88 samples)
- Max 1-min load: 1.7607421875; min available memory: 11574 MB; max container CPU: 105.44%; max container memory: 1.969GiB
- API retry log lines per condition: {'haiku': 0}
- Missing model/task combinations: none

Infrastructure errors and budget stops are not model failures and are listed separately above.
Two development tasks are far too few to estimate a resolve rate for the final benchmark.

