# GitHub Actions round clean50b_gha_20261116_055636

clean50 batch B: 20 single-PR development tasks x Luna / Haiku / GPT-5.4 mini = 60 runs. Development tasks, not a held-out benchmark. One run per model and task.

Generated 2026-11-16T06:07:03Z; manifest `tasks/rounds/clean50_b_actions.json`; code ['ba731a4481f80b4bf030002fbd5a82ecf2584671']; grader ['1.4'].

## Completeness (not the workflow colour)

- Expected: 20 tasks x 3 conditions = 60 combinations (60 unique in the assignment)
- With a record: 1; with a valid model score: **1**
- Budget stops: none
- Infrastructure failures: none
- Missing: ['sqlglot__pr7278__luna', 'sqlglot__pr7278__haiku', 'sqlglot__pr7278__mini54', 'sqlglot__pr7405__haiku', 'sqlglot__pr7405__mini54', 'sqlglot__pr7405__luna', 'sqlglot__pr7718__mini54', 'sqlglot__pr7718__luna', 'sqlglot__pr7718__haiku', 'sqlglot__pr7791__luna', 'sqlglot__pr7791__haiku', 'sqlglot__pr7791__mini54', 'sqlglot__pr7281__haiku', 'sqlglot__pr7281__mini54', 'sqlglot__pr7281__luna', 'sqlglot__pr7656__mini54', 'sqlglot__pr7656__luna', 'sqlglot__pr7656__haiku', 'sqlglot__pr7686__luna', 'sqlglot__pr7686__haiku', 'sqlglot__pr7686__mini54', 'sqlglot__pr8025__haiku', 'sqlglot__pr8025__mini54', 'sqlglot__pr8025__luna', 'sqlglot__pr8247__mini54', 'sqlglot__pr8247__luna', 'sqlglot__pr8247__haiku', 'sqlglot__pr8324__luna', 'sqlglot__pr8324__mini54', 'sqlglot__pr8467__haiku', 'sqlglot__pr8467__mini54', 'sqlglot__pr8467__luna', 'sqlglot__pr9043__mini54', 'sqlglot__pr9043__luna', 'sqlglot__pr9043__haiku', 'sqlglot__pr7665__luna', 'sqlglot__pr7665__haiku', 'sqlglot__pr7665__mini54', 'sqlglot__pr7737__haiku', 'sqlglot__pr7737__mini54', 'sqlglot__pr7737__luna', 'sqlglot__pr8879__mini54', 'sqlglot__pr8879__luna', 'sqlglot__pr8879__haiku', 'sqlglot__pr7955__luna', 'sqlglot__pr7955__haiku', 'sqlglot__pr7955__mini54', 'sqlglot__pr8144__haiku', 'sqlglot__pr8144__mini54', 'sqlglot__pr8144__luna', 'sqlglot__pr8158__mini54', 'sqlglot__pr8158__luna', 'sqlglot__pr8158__haiku', 'sqlglot__pr8219__luna', 'sqlglot__pr8219__haiku', 'sqlglot__pr8219__mini54', 'sqlglot__pr8221__haiku', 'sqlglot__pr8221__mini54', 'sqlglot__pr8221__luna']
- Needs rerun: ['sqlglot__pr7278__luna', 'sqlglot__pr7278__haiku', 'sqlglot__pr7278__mini54', 'sqlglot__pr7405__haiku', 'sqlglot__pr7405__mini54', 'sqlglot__pr7405__luna', 'sqlglot__pr7718__mini54', 'sqlglot__pr7718__luna', 'sqlglot__pr7718__haiku', 'sqlglot__pr7791__luna', 'sqlglot__pr7791__haiku', 'sqlglot__pr7791__mini54', 'sqlglot__pr7281__haiku', 'sqlglot__pr7281__mini54', 'sqlglot__pr7281__luna', 'sqlglot__pr7656__mini54', 'sqlglot__pr7656__luna', 'sqlglot__pr7656__haiku', 'sqlglot__pr7686__luna', 'sqlglot__pr7686__haiku', 'sqlglot__pr7686__mini54', 'sqlglot__pr8025__haiku', 'sqlglot__pr8025__mini54', 'sqlglot__pr8025__luna', 'sqlglot__pr8247__mini54', 'sqlglot__pr8247__luna', 'sqlglot__pr8247__haiku', 'sqlglot__pr8324__luna', 'sqlglot__pr8324__mini54', 'sqlglot__pr8467__haiku', 'sqlglot__pr8467__mini54', 'sqlglot__pr8467__luna', 'sqlglot__pr9043__mini54', 'sqlglot__pr9043__luna', 'sqlglot__pr9043__haiku', 'sqlglot__pr7665__luna', 'sqlglot__pr7665__haiku', 'sqlglot__pr7665__mini54', 'sqlglot__pr7737__haiku', 'sqlglot__pr7737__mini54', 'sqlglot__pr7737__luna', 'sqlglot__pr8879__mini54', 'sqlglot__pr8879__luna', 'sqlglot__pr8879__haiku', 'sqlglot__pr7955__luna', 'sqlglot__pr7955__haiku', 'sqlglot__pr7955__mini54', 'sqlglot__pr8144__haiku', 'sqlglot__pr8144__mini54', 'sqlglot__pr8144__luna', 'sqlglot__pr8158__mini54', 'sqlglot__pr8158__luna', 'sqlglot__pr8158__haiku', 'sqlglot__pr8219__luna', 'sqlglot__pr8219__haiku', 'sqlglot__pr8219__mini54', 'sqlglot__pr8221__haiku', 'sqlglot__pr8221__mini54', 'sqlglot__pr8221__luna']; duplicate valid results: none
- Complete: **no**

## Per model

| condition | model | expected | valid_scores | resolved | model_failure | mean_score_over_valid | budget_exceeded | infra_error | missing | ended_by_step_or_time_limit | exit_statuses | api_retry_log_lines | api_cost_usd_estimate | prompt_tokens | completion_tokens | agent_seconds | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 20 | 0 | 0 | 0 |  | 0 | 0 | 20 | 0 | {'None': 20} | 0 | 0 | 0 | 0 | 0 | 0 |
| haiku | anthropic/claude-haiku-5-5 | 20 | 1 | 1 | 0 | 1.0 | 0 | 0 | 19 | 0 | {'None': 19, 'Submitted': 1} | 0 | 0.00659 | 110573 | 6864 | 101.9 | 23.0 |
| mini54 | openai/gpt-5.4-mini | 20 | 0 | 0 | 0 |  | 0 | 0 | 20 | 0 | {'None': 20} | 0 | 0 | 0 | 0 | 0 | 0 |

Infrastructure errors, budget stops and missing runs are not model failures. Estimates from litellm's price table and the token usage reported by the providers, including per-run access checks and every attempt. Not a provider invoice.

## Per tier (resolved / valid scores)

No size tier is recorded in the task files of this batch; see tasks/rounds/clean50_b_selection.md.

| tier | luna | haiku | mini54 |
|---|---|---|---|
| - | 0/0 | 1/1 | 0/0 |

## Per task and model

| instance_id | n_prs | tier | shard | condition | outcome | category | score | f2p | p2p_not_passed | unexpected_failures | exit_status | attempts | api_calls | cost_usd | prompt_tokens | completion_tokens | agent_seconds | model_query_seconds | tool_seconds | eval_seconds | tag | exit_reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sqlglot__pr7278 |  | - | 0 | luna | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7278 |  | - | 0 | haiku | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7278 |  | - | 0 | mini54 | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7281 |  | - | 4 | luna | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7281 |  | - | 4 | haiku | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7281 |  | - | 4 | mini54 | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7405 |  | - | 1 | luna | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7405 |  | - | 1 | haiku | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7405 |  | - | 1 | mini54 | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7656 |  | - | 5 | luna | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7656 |  | - | 5 | haiku | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7656 |  | - | 5 | mini54 | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7665 |  | - | 12 | luna | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7665 |  | - | 12 | haiku | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7665 |  | - | 12 | mini54 | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7686 |  | - | 6 | luna | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7686 |  | - | 6 | haiku | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7686 |  | - | 6 | mini54 | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7718 |  | - | 2 | luna | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7718 |  | - | 2 | haiku | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7718 |  | - | 2 | mini54 | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7737 |  | - | 13 | luna | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7737 |  | - | 13 | haiku | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7737 |  | - | 13 | mini54 | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7791 |  | - | 3 | luna | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7791 |  | - | 3 | haiku | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7791 |  | - | 3 | mini54 | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7955 |  | - | 15 | luna | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7955 |  | - | 15 | haiku | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr7955 |  | - | 15 | mini54 | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8025 |  | - | 7 | luna | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8025 |  | - | 7 | haiku | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8025 |  | - | 7 | mini54 | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8144 |  | - | 16 | luna | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8144 |  | - | 16 | haiku | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8144 |  | - | 16 | mini54 | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8158 |  | - | 17 | luna | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8158 |  | - | 17 | haiku | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8158 |  | - | 17 | mini54 | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8219 |  | - | 18 | luna | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8219 |  | - | 18 | haiku | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8219 |  | - | 18 | mini54 | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8221 |  | - | 19 | luna | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8221 |  | - | 19 | haiku | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8221 |  | - | 19 | mini54 | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8247 |  | - | 8 | luna | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8247 |  | - | 8 | haiku | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8247 |  | - | 8 | mini54 | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8324 |  | - | 9 | luna | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8324 |  | - | 9 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 10 | 0.00659 | 110573 | 6864 | 101.9 | 33.92 | 67.91 | 23.0 | d1 | completed |
| sqlglot__pr8324 |  | - | 9 | mini54 | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8467 |  | - | 10 | luna | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8467 |  | - | 10 | haiku | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8467 |  | - | 10 | mini54 | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8879 |  | - | 14 | luna | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8879 |  | - | 14 | haiku | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr8879 |  | - | 14 | mini54 | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr9043 |  | - | 11 | luna | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr9043 |  | - | 11 | haiku | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| sqlglot__pr9043 |  | - | 11 | mini54 | missing |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

## Tasks on which the models differ

- sqlglot__pr8324: {'luna': 'missing', 'haiku': 'resolved', 'mini54': 'missing'}

## Patches to review by hand

- sqlglot__pr8324__haiku: resolved here but not by every model

## Measured

- Max overlapping shards: 0; max overlapping agents: 1
- First shard start None, last shard end None: None s
- Shard time: sum 0 s, longest 0 s
- Preparation (sum over shards): environment 0 s, base images 0 s, task images 0 s, reference checks 0 s
- API cost estimate: runs $0.00659, pre-launch model checks $0; sum of run budgets $21.0
- Shard time runs from the start of environment preparation to the shard's last step; runner queueing, checkout and the plan/precheck/aggregate jobs are not included. Overlap is computed from recorded start/end times.

## Shards

| tag | shard | n_tasks | n_slots_run | seconds | cpus | mem_gb | env_seconds | base_image_seconds | task_image_seconds | reference_check_seconds | base_builds | base_reuses | freeze_ok | disk_free_gb_end |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
