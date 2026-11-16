# GitHub Actions round r5_hardsingle_gha_20261116_044739

23 filtered single-PR challenge tasks (round 5, hard tier by size of the reference change) x Luna / Haiku / GPT-5.4 mini = 69 runs. These are filtered challenge tasks and do not represent the distribution of everyday sqlglot PRs. Prompts were drafted by AI from the commit message, reference patch and tests; no human has reviewed them. One run per model and task.

Generated 2026-11-16T05:09:19Z; manifest `tasks/rounds/r5_hardsingle_actions.json`; code ['b9d25ed6da4becee1d8ed947d9af82b20b6ebe41']; grader ['1.4'].

## Completeness (not the workflow colour)

- Expected: 23 tasks x 3 conditions = 69 combinations (69 unique in the assignment)
- With a record: 69; with a valid model score: **69**
- Budget stops: none
- Infrastructure failures: none
- Missing: none
- Needs rerun: none; duplicate valid results: none
- Complete: **yes**

## Per model

| condition | model | expected | valid_scores | resolved | model_failure | mean_score_over_valid | budget_exceeded | infra_error | missing | ended_by_step_or_time_limit | exit_statuses | api_retry_log_lines | api_cost_usd_estimate | prompt_tokens | completion_tokens | agent_seconds | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 23 | 23 | 20 | 3 | 0.9312 | 0 | 0 | 0 | 1 | {'LimitsExceeded': 1, 'Submitted': 22} | 1 | 0.249317 | 8493322 | 180873 | 3596.6 | 692.8 |
| haiku | anthropic/claude-haiku-5-5 | 23 | 23 | 23 | 0 | 1.0 | 0 | 0 | 0 | 0 | {'Submitted': 23} | 0 | 0.305639 | 8098279 | 285073 | 2268.0 | 729.9 |
| mini54 | openai/gpt-5.4-mini | 23 | 23 | 5 | 18 | 0.2681 | 0 | 0 | 0 | 0 | {'RepeatedFormatError': 1, 'Submitted': 22} | 3 | 1.910657 | 7101024 | 139602 | 1854.4 | 737.2 |

Infrastructure errors, budget stops and missing runs are not model failures. Estimates from litellm's price table and the token usage reported by the providers, including per-run access checks and every attempt. Not a provider invoice.

## Per tier (resolved / valid scores)

All tasks are hard-tier single-PR tasks from the round-5 pool. composite_overlap: the PR is also a member of that round-4 composite task, so results on the two are not independent. notes_recommend: the prompt drafter's keep/review recommendation (tasks/rounds/r5_notes/).

| tier | luna | haiku | mini54 |
|---|---|---|---|
| hard_single | 20/23 | 23/23 | 5/23 |

## Per task and model

| instance_id | n_prs | tier | shard | condition | outcome | category | score | f2p | p2p_not_passed | unexpected_failures | exit_status | attempts | api_calls | cost_usd | prompt_tokens | completion_tokens | agent_seconds | model_query_seconds | tool_seconds | eval_seconds | tag | exit_reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sqlglot__pr6671 |  | hard_single | 13 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 15 | 0.005767 | 162730 | 4408 | 700.8 | 691.52 | 9.14 | 38.5 | d1 | completed |
| sqlglot__pr6671 |  | hard_single | 13 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 8 | 0.005818 | 74181 | 6302 | 40.0 | 28.18 | 11.79 | 38.2 | d1 | completed |
| sqlglot__pr6671 |  | hard_single | 13 | mini54 | model_failure | regression | 0.0 | 1/1 | 3 | 0 | Submitted | 1 | 16 | 0.049938 | 167826 | 5095 | 46.1 | 36.56 | 9.45 | 40.4 | d1 | completed |
| sqlglot__pr6728 |  | hard_single | 12 | luna | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 11 | 0.005206 | 119980 | 4069 | 65.5 | 56.97 | 8.41 | 34.1 | d1 | completed |
| sqlglot__pr6728 |  | hard_single | 12 | haiku | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 11 | 0.00934 | 154883 | 10089 | 60.9 | 50.54 | 10.3 | 34.0 | d1 | completed |
| sqlglot__pr6728 |  | hard_single | 12 | mini54 | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 10 | 0.033973 | 93088 | 3578 | 27.9 | 23.37 | 4.5 | 34.3 | d1 | completed |
| sqlglot__pr6814 |  | hard_single | 4 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 26 | 0.014501 | 600006 | 8560 | 160.4 | 145.97 | 14.21 | 41.2 | d1 | completed |
| sqlglot__pr6814 |  | hard_single | 4 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 12 | 0.010424 | 230399 | 9354 | 56.1 | 43.66 | 12.36 | 40.1 | d1 | completed |
| sqlglot__pr6814 |  | hard_single | 4 | mini54 | model_failure | functional_fail | 0.0 | 0/1 | 0 | 0 | Submitted | 1 | 19 | 0.085511 | 352109 | 5384 | 54.6 | 43.96 | 10.5 | 43.6 | d1 | completed |
| sqlglot__pr7069 |  | hard_single | 17 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 20 | 0.009477 | 320226 | 6737 | 118.6 | 103.73 | 14.75 | 31.3 | d1 | completed |
| sqlglot__pr7069 |  | hard_single | 17 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 12 | 0.005787 | 113040 | 5516 | 39.2 | 27.84 | 11.22 | 30.0 | d1 | completed |
| sqlglot__pr7069 |  | hard_single | 17 | mini54 | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 19 | 0.069635 | 197477 | 4108 | 49.2 | 37.79 | 11.28 | 33.6 | d1 | completed |
| sqlglot__pr7141 |  | hard_single | 19 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 15 | 0.00912 | 256958 | 6983 | 124.0 | 111.87 | 11.99 | 38.5 | d1 | completed |
| sqlglot__pr7141 |  | hard_single | 19 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 15 | 0.014407 | 319203 | 14386 | 84.9 | 66.53 | 18.27 | 39.8 | d1 | completed |
| sqlglot__pr7141 |  | hard_single | 19 | mini54 | model_failure | functional_fail | 0.0 | 0/1 | 0 | 0 | Submitted | 1 | 31 | 0.136988 | 729703 | 8899 | 84.8 | 67.57 | 16.89 | 39.4 | d1 | completed |
| sqlglot__pr7187 |  | hard_single | 2 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 13 | 0.00965 | 231543 | 8101 | 103.4 | 92.71 | 10.57 | 23.7 | d1 | completed |
| sqlglot__pr7187 |  | hard_single | 2 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 14 | 0.011273 | 219329 | 11933 | 67.6 | 55.43 | 12.15 | 24.9 | d1 | completed |
| sqlglot__pr7187 |  | hard_single | 2 | mini54 | model_failure | fail_and_regression | 0.0 | 0/1 | 1 | 0 | Submitted | 1 | 24 | 0.111682 | 421002 | 5708 | 50.6 | 42.88 | 7.58 | 23.8 | d1 | completed |
| sqlglot__pr7188 |  | hard_single | 3 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 15 | 0.007991 | 211201 | 6368 | 95.6 | 84.6 | 10.94 | 24.4 | d1 | completed |
| sqlglot__pr7188 |  | hard_single | 3 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 11 | 0.00567 | 108717 | 5583 | 33.9 | 27.08 | 6.73 | 24.0 | d1 | completed |
| sqlglot__pr7188 |  | hard_single | 3 | mini54 | model_failure | functional_fail | 0.0 | 0/1 | 0 | 0 | Submitted | 1 | 20 | 0.097667 | 321852 | 6696 | 53.6 | 45.56 | 7.77 | 23.6 | d1 | completed |
| sqlglot__pr7398 |  | hard_single | 10 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 15 | 0.005508 | 162436 | 3751 | 73.0 | 61.73 | 11.11 | 30.1 | d1 | completed |
| sqlglot__pr7398 |  | hard_single | 10 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 16 | 0.007736 | 228487 | 5993 | 43.1 | 32.78 | 10.28 | 29.3 | d1 | completed |
| sqlglot__pr7398 |  | hard_single | 10 | mini54 | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 15 | 0.048756 | 125674 | 3832 | 34.9 | 26.81 | 7.93 | 29.2 | d1 | completed |
| sqlglot__pr7442 |  | hard_single | 21 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 13 | 0.003966 | 100286 | 3176 | 55.5 | 50.57 | 4.87 | 32.7 | d1 | completed |
| sqlglot__pr7442 |  | hard_single | 21 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 9 | 0.003109 | 58045 | 2701 | 20.8 | 16.93 | 3.79 | 32.9 | d1 | completed |
| sqlglot__pr7442 |  | hard_single | 21 | mini54 | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 10 | 0.02233 | 79934 | 1839 | 20.5 | 15.39 | 5.01 | 32.7 | d1 | completed |
| sqlglot__pr7457 |  | hard_single | 15 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 17 | 0.008303 | 235102 | 6288 | 94.9 | 87.49 | 7.28 | 24.2 | d1 | completed |
| sqlglot__pr7457 |  | hard_single | 15 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 14 | 0.008988 | 193060 | 8230 | 53.9 | 46.5 | 7.34 | 24.2 | d1 | completed |
| sqlglot__pr7457 |  | hard_single | 15 | mini54 | model_failure | functional_fail | 0.0 | 0/1 | 0 | 0 | Submitted | 1 | 20 | 0.092236 | 212697 | 6344 | 51.2 | 43.21 | 7.7 | 22.8 | d1 | completed |
| sqlglot__pr7463 |  | hard_single | 11 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 38 | 0.018893 | 735716 | 14495 | 234.0 | 217.81 | 15.97 | 21.5 | d1 | completed |
| sqlglot__pr7463 |  | hard_single | 11 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 19 | 0.015375 | 388178 | 15204 | 80.1 | 69.85 | 10.21 | 21.3 | d1 | completed |
| sqlglot__pr7463 |  | hard_single | 11 | mini54 | model_failure | functional_fail | 0.0 | 0/1 | 0 | 0 | Submitted | 1 | 26 | 0.121343 | 419903 | 9382 | 77.3 | 68.03 | 9.08 | 22.4 | d1 | completed |
| sqlglot__pr7584 |  | hard_single | 6 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 13 | 0.005703 | 146085 | 4390 | 71.4 | 64.09 | 7.2 | 21.8 | d1 | completed |
| sqlglot__pr7584 |  | hard_single | 6 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 9 | 0.005803 | 108097 | 5396 | 34.8 | 26.03 | 8.71 | 22.3 | d1 | completed |
| sqlglot__pr7584 |  | hard_single | 6 | mini54 | model_failure | functional_fail | 0.0 | 0/1 | 0 | 0 | Submitted | 1 | 28 | 0.117222 | 464018 | 8832 | 701.2 | 679.86 | 21.1 | 22.6 | d1 | completed |
| sqlglot__pr8068 |  | hard_single | 18 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 14 | 0.008629 | 183787 | 8234 | 105.2 | 97.06 | 8.09 | 22.0 | d1 | completed |
| sqlglot__pr8068 |  | hard_single | 18 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 12 | 0.007792 | 169125 | 7022 | 41.7 | 36.35 | 5.34 | 23.2 | d1 | completed |
| sqlglot__pr8068 |  | hard_single | 18 | mini54 | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 13 | 0.057119 | 163700 | 4268 | 36.3 | 30.63 | 5.57 | 21.3 | d1 | completed |
| sqlglot__pr8122 |  | hard_single | 20 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 12 | 0.007305 | 164087 | 6004 | 88.0 | 76.25 | 11.59 | 36.8 | d1 | completed |
| sqlglot__pr8122 |  | hard_single | 20 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 18 | 0.012226 | 387189 | 8852 | 55.8 | 45.15 | 10.49 | 37.0 | d1 | completed |
| sqlglot__pr8122 |  | hard_single | 20 | mini54 | model_failure | functional_fail | 0.0 | 0/1 | 0 | 0 | Submitted | 1 | 22 | 0.133796 | 384053 | 9542 | 78.6 | 55.75 | 22.65 | 38.2 | d1 | completed |
| sqlglot__pr8202 |  | hard_single | 5 | luna | model_failure | functional_fail | 0.6667 | 2/3 | 0 | 0 | Submitted | 1 | 23 | 0.015979 | 558757 | 12178 | 222.6 | 163.78 | 58.51 | 28.2 | d1 | completed |
| sqlglot__pr8202 |  | hard_single | 5 | haiku | resolved | resolved | 1.0 | 3/3 | 0 | 0 | Submitted | 1 | 28 | 0.031644 | 1017478 | 29176 | 284.2 | 140.25 | 143.77 | 27.0 | d1 | completed |
| sqlglot__pr8202 |  | hard_single | 5 | mini54 | model_failure | functional_fail | 0.3333 | 1/3 | 0 | 0 | Submitted | 1 | 26 | 0.151415 | 474655 | 9685 | 72.9 | 58.88 | 13.83 | 27.7 | d1 | completed |
| sqlglot__pr8246 |  | hard_single | 7 | luna | resolved | resolved | 1.0 | 3/3 | 0 | 0 | Submitted | 1 | 20 | 0.012006 | 413635 | 8221 | 147.7 | 136.88 | 10.74 | 22.4 | d1 | completed |
| sqlglot__pr8246 |  | hard_single | 7 | haiku | resolved | resolved | 1.0 | 3/3 | 0 | 0 | Submitted | 1 | 14 | 0.011498 | 284013 | 9921 | 95.0 | 47.27 | 47.64 | 22.6 | d1 | completed |
| sqlglot__pr8246 |  | hard_single | 7 | mini54 | model_failure | functional_fail | 0.3333 | 1/3 | 0 | 0 | Submitted | 1 | 16 | 0.071989 | 239575 | 5794 | 47.8 | 38.78 | 8.97 | 22.1 | d1 | completed |
| sqlglot__pr8524 |  | hard_single | 1 | luna | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 19 | 0.008063 | 229536 | 6690 | 120.1 | 106.32 | 13.56 | 45.9 | d1 | completed |
| sqlglot__pr8524 |  | hard_single | 1 | haiku | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 16 | 0.010906 | 255452 | 10803 | 72.7 | 51.8 | 20.83 | 45.9 | d1 | completed |
| sqlglot__pr8524 |  | hard_single | 1 | mini54 | model_failure | fail_and_regression | 0.0 | 0/2 | 2 | 0 | Submitted | 1 | 11 | 0.051594 | 138808 | 5173 | 39.6 | 28.98 | 10.55 | 57.6 | d1 | completed |
| sqlglot__pr8574 |  | hard_single | 22 | luna | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 17 | 0.007402 | 193057 | 6685 | 101.2 | 88.94 | 12.13 | 29.9 | d1 | completed |
| sqlglot__pr8574 |  | hard_single | 22 | haiku | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 7 | 0.00577 | 60549 | 6907 | 51.9 | 27.71 | 24.18 | 29.1 | d1 | completed |
| sqlglot__pr8574 |  | hard_single | 22 | mini54 | model_failure | regression | 0.0 | 2/2 | 1 | 0 | Submitted | 1 | 14 | 0.067497 | 169585 | 6515 | 48.4 | 36.98 | 11.29 | 30.7 | d1 | completed |
| sqlglot__pr8674 |  | hard_single | 14 | luna | model_failure | functional_fail | 0.75 | 3/4 | 0 | 0 | Submitted | 1 | 28 | 0.016551 | 653702 | 11240 | 180.4 | 162.9 | 17.26 | 30.4 | d1 | completed |
| sqlglot__pr8674 |  | hard_single | 14 | haiku | resolved | resolved | 1.0 | 4/4 | 0 | 0 | Submitted | 1 | 24 | 0.03583 | 1065042 | 33477 | 252.5 | 137.92 | 114.47 | 30.0 | d1 | completed |
| sqlglot__pr8674 |  | hard_single | 14 | mini54 | model_failure | functional_fail | 0.5 | 2/4 | 0 | 0 | Submitted | 1 | 13 | 0.067197 | 150240 | 6639 | 45.4 | 37.54 | 7.83 | 31.4 | d1 | completed |
| sqlglot__pr8682 |  | hard_single | 0 | luna | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 26 | 0.016871 | 705152 | 9463 | 145.7 | 131.9 | 13.63 | 30.4 | d1 | completed |
| sqlglot__pr8682 |  | hard_single | 0 | haiku | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 17 | 0.016664 | 429280 | 15494 | 125.9 | 70.3 | 55.55 | 32.2 | d1 | completed |
| sqlglot__pr8682 |  | hard_single | 0 | mini54 | model_failure | empty_patch | 0.0 | 0/2 |  | 0 | RepeatedFormatError | 1 | 35 | 0.102314 | 631149 | 7328 | 85.7 | 74.32 | 11.02 |  | d1 | completed |
| sqlglot__pr8694 |  | hard_single | 8 | luna | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 17 | 0.010132 | 321860 | 7606 | 150.6 | 101.71 | 48.79 | 46.5 | d1 | completed |
| sqlglot__pr8694 |  | hard_single | 8 | haiku | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 18 | 0.016264 | 434989 | 15156 | 233.6 | 72.26 | 161.19 | 46.1 | d1 | completed |
| sqlglot__pr8694 |  | hard_single | 8 | mini54 | model_failure | functional_fail | 0.0 | 0/2 | 0 | 0 | Submitted | 1 | 9 | 0.034671 | 115954 | 2783 | 25.0 | 20.67 | 4.23 | 46.2 | d1 | completed |
| sqlglot__pr8897 |  | hard_single | 16 | luna | model_failure | empty_patch | 0.0 | 0/4 |  | 0 | LimitsExceeded | 1 | 40 | 0.033153 | 1507516 | 20718 | 342.2 | 323.4 | 18.54 |  | d1 | completed |
| sqlglot__pr8897 |  | hard_single | 16 | haiku | resolved | resolved | 1.0 | 4/4 | 0 | 0 | Submitted | 1 | 34 | 0.038584 | 1462999 | 32550 | 306.1 | 150.45 | 155.43 | 37.7 | d1 | completed |
| sqlglot__pr8897 |  | hard_single | 16 | mini54 | model_failure | fail_and_regression | 0.0 | 0/4 | 38 | 0 | Submitted | 1 | 31 | 0.097584 | 674778 | 5207 | 64.0 | 53.42 | 10.23 | 54.7 | d1 | completed |
| sqlglot__pr9075 |  | hard_single | 9 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 18 | 0.009141 | 279964 | 6508 | 95.8 | 85.15 | 10.49 | 38.3 | d1 | completed |
| sqlglot__pr9075 |  | hard_single | 9 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 15 | 0.014731 | 336544 | 15028 | 133.3 | 67.65 | 65.55 | 38.1 | d1 | completed |
| sqlglot__pr9075 |  | hard_single | 9 | mini54 | model_failure | fail_and_regression | 0.0 | 0/1 | 2 | 0 | Submitted | 1 | 25 | 0.0882 | 373244 | 6971 | 58.8 | 49.18 | 9.33 | 38.9 | d1 | completed |

## Tasks on which the models differ

- sqlglot__pr8682: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'empty_patch'}
- sqlglot__pr8524: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'fail_and_regression'}
- sqlglot__pr7187: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'fail_and_regression'}
- sqlglot__pr7188: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'functional_fail'}
- sqlglot__pr6814: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'functional_fail'}
- sqlglot__pr8202: {'luna': 'functional_fail', 'haiku': 'resolved', 'mini54': 'functional_fail'}
- sqlglot__pr7584: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'functional_fail'}
- sqlglot__pr8246: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'functional_fail'}
- sqlglot__pr8694: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'functional_fail'}
- sqlglot__pr9075: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'fail_and_regression'}
- sqlglot__pr7463: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'functional_fail'}
- sqlglot__pr6671: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'regression'}
- sqlglot__pr8674: {'luna': 'functional_fail', 'haiku': 'resolved', 'mini54': 'functional_fail'}
- sqlglot__pr7457: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'functional_fail'}
- sqlglot__pr8897: {'luna': 'empty_patch', 'haiku': 'resolved', 'mini54': 'fail_and_regression'}
- sqlglot__pr7141: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'functional_fail'}
- sqlglot__pr8122: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'functional_fail'}
- sqlglot__pr8574: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'regression'}

## Patches to review by hand

- sqlglot__pr8682__luna: resolved here but not by every model
- sqlglot__pr8682__haiku: resolved here but not by every model
- sqlglot__pr8682__mini54: category empty_patch; exit status RepeatedFormatError
- sqlglot__pr8524__haiku: resolved here but not by every model
- sqlglot__pr8524__mini54: category fail_and_regression
- sqlglot__pr8524__luna: resolved here but not by every model
- sqlglot__pr7187__mini54: category fail_and_regression
- sqlglot__pr7187__luna: resolved here but not by every model
- sqlglot__pr7187__haiku: resolved here but not by every model
- sqlglot__pr7188__luna: resolved here but not by every model
- sqlglot__pr7188__haiku: resolved here but not by every model
- sqlglot__pr7188__mini54: category functional_fail
- sqlglot__pr6814__haiku: resolved here but not by every model
- sqlglot__pr6814__mini54: category functional_fail
- sqlglot__pr6814__luna: resolved here but not by every model
- sqlglot__pr8202__mini54: category functional_fail
- sqlglot__pr8202__luna: category functional_fail
- sqlglot__pr8202__haiku: resolved here but not by every model
- sqlglot__pr7584__luna: resolved here but not by every model
- sqlglot__pr7584__haiku: resolved here but not by every model
- sqlglot__pr7584__mini54: category functional_fail
- sqlglot__pr8246__haiku: resolved here but not by every model
- sqlglot__pr8246__mini54: category functional_fail
- sqlglot__pr8246__luna: resolved here but not by every model
- sqlglot__pr8694__mini54: category functional_fail
- sqlglot__pr8694__luna: resolved here but not by every model
- sqlglot__pr8694__haiku: resolved here but not by every model
- sqlglot__pr9075__luna: resolved here but not by every model
- sqlglot__pr9075__haiku: resolved here but not by every model
- sqlglot__pr9075__mini54: category fail_and_regression
- sqlglot__pr7463__mini54: category functional_fail
- sqlglot__pr7463__luna: resolved here but not by every model
- sqlglot__pr7463__haiku: resolved here but not by every model
- sqlglot__pr6671__haiku: resolved here but not by every model
- sqlglot__pr6671__mini54: category regression
- sqlglot__pr6671__luna: resolved here but not by every model
- sqlglot__pr8674__mini54: category functional_fail
- sqlglot__pr8674__luna: category functional_fail
- sqlglot__pr8674__haiku: resolved here but not by every model
- sqlglot__pr7457__luna: resolved here but not by every model
- sqlglot__pr7457__haiku: resolved here but not by every model
- sqlglot__pr7457__mini54: category functional_fail
- sqlglot__pr8897__haiku: resolved here but not by every model
- sqlglot__pr8897__mini54: category fail_and_regression
- sqlglot__pr8897__luna: category empty_patch; exit status LimitsExceeded
- sqlglot__pr7141__haiku: resolved here but not by every model
- sqlglot__pr7141__mini54: category functional_fail
- sqlglot__pr7141__luna: resolved here but not by every model
- sqlglot__pr8122__mini54: category functional_fail
- sqlglot__pr8122__luna: resolved here but not by every model
- sqlglot__pr8122__haiku: resolved here but not by every model
- sqlglot__pr8574__haiku: resolved here but not by every model
- sqlglot__pr8574__mini54: category regression
- sqlglot__pr8574__luna: resolved here but not by every model

## Measured

- Max overlapping shards: 23; max overlapping agents: 22
- First shard start 2026-11-16T04:49:26Z, last shard end 2026-11-16T05:07:46Z: 1101 s
- Shard time: sum 13830 s, longest 1099 s
- Preparation (sum over shards): environment 1002.6 s, base images 646.1 s, task images 67.8 s, reference checks 732.6 s
- API cost estimate: runs $2.465613, pre-launch model checks $0.000241; sum of run budgets $24.15
- Shard time runs from the start of environment preparation to the shard's last step; runner queueing, checkout and the plan/precheck/aggregate jobs are not included. Overlap is computed from recorded start/end times.

## Shards

| tag | shard | n_tasks | n_slots_run | seconds | cpus | mem_gb | env_seconds | base_image_seconds | task_image_seconds | reference_check_seconds | base_builds | base_reuses | freeze_ok | disk_free_gb_end |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| d1 | 0 | 1 | 3 | 577 | 4 | 15.3 | 36.1 | 23.4 | 2.0 | 31.1 | 1 | 0 | True | 92.1 |
| d1 | 1 | 1 | 3 | 586 | 4 | 15.6 | 56.0 | 32.5 | 4.2 | 45.7 | 1 | 0 | True | 88.6 |
| d1 | 2 | 1 | 3 | 449 | 4 | 15.3 | 40.2 | 22.3 | 1.9 | 23.8 | 1 | 0 | True | 92.1 |
| d1 | 3 | 1 | 3 | 405 | 4 | 15.3 | 39.1 | 24.5 | 1.9 | 24.2 | 1 | 0 | True | 92.1 |
| d1 | 4 | 1 | 3 | 614 | 4 | 15.6 | 53.1 | 32.0 | 4.3 | 41.9 | 1 | 0 | True | 88.6 |
| d1 | 5 | 1 | 3 | 828 | 4 | 15.6 | 46.9 | 36.4 | 4.1 | 26.7 | 1 | 0 | True | 88.6 |
| d1 | 6 | 1 | 3 | 1034 | 4 | 15.3 | 40.3 | 24.7 | 1.9 | 22.2 | 1 | 0 | True | 92.1 |
| d1 | 7 | 1 | 3 | 522 | 4 | 15.3 | 39.0 | 23.8 | 1.9 | 21.9 | 1 | 0 | True | 92.1 |
| d1 | 8 | 1 | 3 | 734 | 4 | 15.6 | 43.5 | 31.6 | 4.2 | 46.3 | 1 | 0 | True | 88.6 |
| d1 | 9 | 1 | 3 | 548 | 4 | 15.3 | 35.3 | 23.3 | 1.9 | 37.9 | 1 | 0 | True | 92.1 |
| d1 | 10 | 1 | 3 | 412 | 4 | 15.6 | 50.2 | 36.5 | 4.1 | 29.7 | 1 | 0 | True | 88.6 |
| d1 | 11 | 1 | 3 | 613 | 4 | 15.3 | 33.8 | 21.0 | 1.9 | 21.2 | 1 | 0 | True | 92.1 |
| d1 | 12 | 1 | 3 | 448 | 4 | 15.6 | 48.6 | 34.0 | 3.7 | 35.7 | 1 | 0 | True | 88.6 |
| d1 | 13 | 1 | 3 | 1099 | 4 | 15.6 | 48.1 | 30.6 | 4.1 | 38.4 | 1 | 0 | True | 88.6 |
| d1 | 14 | 1 | 3 | 727 | 4 | 15.3 | 36.2 | 24.0 | 1.9 | 29.9 | 1 | 0 | True | 92.1 |
| d1 | 15 | 1 | 3 | 425 | 4 | 15.3 | 37.8 | 24.5 | 2.0 | 24.8 | 1 | 0 | True | 92.1 |
| d1 | 16 | 1 | 3 | 967 | 4 | 15.3 | 41.7 | 23.8 | 2.0 | 37.0 | 1 | 0 | True | 92.0 |
| d1 | 17 | 1 | 3 | 497 | 4 | 15.6 | 48.2 | 34.7 | 4.0 | 32.9 | 1 | 0 | True | 88.6 |
| d1 | 18 | 1 | 3 | 398 | 4 | 15.3 | 35.6 | 23.4 | 1.9 | 21.3 | 1 | 0 | True | 92.1 |
| d1 | 19 | 1 | 3 | 582 | 4 | 15.6 | 49.3 | 29.4 | 3.7 | 39.7 | 1 | 0 | True | 88.6 |
| d1 | 20 | 1 | 3 | 532 | 4 | 15.6 | 52.4 | 31.1 | 4.4 | 36.9 | 1 | 0 | True | 88.6 |
| d1 | 21 | 1 | 3 | 389 | 4 | 15.6 | 51.4 | 34.8 | 3.9 | 33.8 | 1 | 0 | True | 88.6 |
| d1 | 22 | 1 | 3 | 445 | 4 | 15.3 | 39.8 | 23.8 | 1.9 | 29.6 | 1 | 0 | True | 92.1 |
