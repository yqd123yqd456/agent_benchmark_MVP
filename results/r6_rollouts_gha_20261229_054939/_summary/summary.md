# GitHub Actions round r6_rollouts_gha_20261229_054939

Controlled multi-rollout experiment: the 14 composite tasks x 8 independent rollouts of GPT-5.4 mini = 112 runs, one task per shard. Every episode runs through rlenv.SQLGlotEnv (rlenv/harness_env.yaml); prompt, limits and grader are those of the composite pilot r4c. Purpose: within-task reward variance under a fixed policy. Development tasks; not a training run.

Generated 2026-12-29T06:37:27Z; manifest `tasks/rounds/r6_composite_rollouts.json`; code ['6fef1b9ba4de1d49b1007c74ef372779f4c85b63']; grader ['1.4'].

## Completeness (not the workflow colour)

- Expected: 14 tasks x 8 conditions = 112 combinations (112 unique in the assignment)
- With a record: 112; with a valid model score: **112**
- Budget stops: none
- Infrastructure failures: none
- Missing: none
- Needs rerun: none; duplicate valid results: none
- Complete: **yes**

## Per model

| condition | model | expected | valid_scores | resolved | model_failure | mean_score_over_valid | budget_exceeded | infra_error | missing | ended_by_step_or_time_limit | exit_statuses | api_retry_log_lines | api_cost_usd_estimate | prompt_tokens | completion_tokens | agent_seconds | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54_r1 | openai/gpt-5.4-mini | 14 | 14 | 0 | 14 | 0.0 | 0 | 0 | 0 | 0 | {'RepeatedFormatError': 3, 'Submitted': 11} | 0 | 2.29695 | 8888483 | 102546 | 962.3 | 1382.3 |
| mini54_r2 | openai/gpt-5.4-mini | 14 | 14 | 0 | 14 | 0.1071 | 0 | 0 | 0 | 0 | {'RepeatedFormatError': 3, 'Submitted': 11} | 2 | 2.328322 | 9094412 | 114633 | 1004.1 | 377.9 |
| mini54_r3 | openai/gpt-5.4-mini | 14 | 14 | 0 | 14 | 0.0518 | 0 | 0 | 0 | 0 | {'RepeatedFormatError': 1, 'Submitted': 13} | 2 | 2.449918 | 9131413 | 104806 | 844.1 | 419.6 |
| mini54_r4 | openai/gpt-5.4-mini | 14 | 14 | 0 | 14 | 0.0429 | 0 | 0 | 0 | 0 | {'RepeatedFormatError': 3, 'Submitted': 11} | 2 | 2.400668 | 11224076 | 118236 | 1594.8 | 1336.8 |
| mini54_r5 | openai/gpt-5.4-mini | 14 | 14 | 0 | 14 | 0.1191 | 0 | 0 | 0 | 0 | {'Submitted': 14} | 2 | 2.117813 | 10793331 | 116879 | 1400.5 | 535.3 |
| mini54_r6 | openai/gpt-5.4-mini | 14 | 14 | 0 | 14 | 0.1214 | 0 | 0 | 0 | 0 | {'RepeatedFormatError': 1, 'Submitted': 13} | 0 | 1.968855 | 9854805 | 106931 | 946.8 | 752.1 |
| mini54_r7 | openai/gpt-5.4-mini | 14 | 14 | 0 | 14 | 0.0191 | 0 | 0 | 0 | 0 | {'RepeatedFormatError': 3, 'Submitted': 11} | 0 | 2.265755 | 12505346 | 119856 | 1075.8 | 294.5 |
| mini54_r8 | openai/gpt-5.4-mini | 14 | 14 | 0 | 14 | 0.0805 | 0 | 0 | 0 | 0 | {'RepeatedFormatError': 2, 'Submitted': 12} | 1 | 1.790844 | 9481003 | 108611 | 1583.5 | 475.8 |

Infrastructure errors, budget stops and missing runs are not model failures. Estimates from litellm's price table and the token usage reported by the providers, including per-run access checks and every attempt. Not a provider invoice.

## Per tier (resolved / valid scores)

tier = compositeN, N = number of consecutive PRs in the task. A lower pass rate on larger groups does not by itself show harder reasoning.

| tier | mini54_r1 | mini54_r2 | mini54_r3 | mini54_r4 | mini54_r5 | mini54_r6 | mini54_r7 | mini54_r8 |
|---|---|---|---|---|---|---|---|---|
| composite3 | 0/1 | 0/1 | 0/1 | 0/1 | 0/1 | 0/1 | 0/1 | 0/1 |
| composite4 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 |
| composite5 | 0/2 | 0/2 | 0/2 | 0/2 | 0/2 | 0/2 | 0/2 | 0/2 |
| composite6 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| composite8 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |

## Per task and model

| instance_id | n_prs | tier | shard | condition | outcome | category | score | f2p | p2p_not_passed | unexpected_failures | exit_status | attempts | api_calls | cost_usd | prompt_tokens | completion_tokens | agent_seconds | model_query_seconds | tool_seconds | eval_seconds | tag | exit_reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sqlglot__w6650_6671 | 8 | composite8 | 7 | mini54_r1 | model_failure | fail_and_regression | 0.0 | 0/4 | 642 | 33 | Submitted | 1 | 22 | 0.114058 | 655547 | 7753 | 52.2 | 45.37 | 6.74 | 30.1 | d1 | completed |
| sqlglot__w6650_6671 | 8 | composite8 | 7 | mini54_r2 | model_failure | fail_and_regression | 0.0 | 0/4 | 3 | 0 | Submitted | 1 | 14 | 0.098942 | 372376 | 5874 | 37.2 | 31.6 | 5.53 | 18.7 | d1 | completed |
| sqlglot__w6650_6671 | 8 | composite8 | 7 | mini54_r3 | model_failure | fail_and_regression | 0.0 | 0/4 | 642 | 33 | Submitted | 1 | 27 | 0.16803 | 711679 | 9374 | 61.2 | 54.23 | 6.86 | 25.0 | d1 | completed |
| sqlglot__w6650_6671 | 8 | composite8 | 7 | mini54_r4 | model_failure | fail_and_regression | 0.0 | 1/4 | 4 | 0 | Submitted | 1 | 34 | 0.182114 | 1118311 | 9455 | 68.6 | 58.92 | 9.46 | 18.9 | d1 | completed |
| sqlglot__w6650_6671 | 8 | composite8 | 7 | mini54_r5 | model_failure | fail_and_regression | 0.0 | 0/4 | 4 | 0 | Submitted | 1 | 17 | 0.088518 | 464841 | 6137 | 57.3 | 50.78 | 6.46 | 18.8 | d1 | completed |
| sqlglot__w6650_6671 | 8 | composite8 | 7 | mini54_r6 | model_failure | fail_and_regression | 0.0 | 1/4 | 5 | 0 | Submitted | 1 | 39 | 0.246055 | 1471458 | 13555 | 103.5 | 93.91 | 9.31 | 17.8 | d1 | completed |
| sqlglot__w6650_6671 | 8 | composite8 | 7 | mini54_r7 | model_failure | fail_and_regression | 0.0 | 1/4 | 4 | 0 | Submitted | 1 | 21 | 0.100704 | 581580 | 6707 | 53.7 | 46.78 | 6.74 | 17.9 | d1 | completed |
| sqlglot__w6650_6671 | 8 | composite8 | 7 | mini54_r8 | model_failure | empty_patch | 0.0 | 0/4 |  | 0 | RepeatedFormatError | 1 | 24 | 0.117205 | 696450 | 8432 | 61.4 | 54.8 | 6.48 |  | d1 | completed |
| sqlglot__w6728_6679 | 4 | composite4 | 13 | mini54_r1 | model_failure | fail_and_regression | 0.0 | 1/5 | 2 | 0 | Submitted | 1 | 27 | 0.126313 | 486837 | 6358 | 52.8 | 41.1 | 11.5 | 30.8 | d1 | completed |
| sqlglot__w6728_6679 | 4 | composite4 | 13 | mini54_r2 | model_failure | functional_fail | 0.6 | 3/5 | 0 | 0 | Submitted | 1 | 21 | 0.148412 | 450305 | 7892 | 64.5 | 48.87 | 15.49 | 28.2 | d1 | completed |
| sqlglot__w6728_6679 | 4 | composite4 | 13 | mini54_r3 | model_failure | functional_fail | 0.6 | 3/5 | 0 | 0 | Submitted | 1 | 20 | 0.17451 | 435946 | 8059 | 63.2 | 46.6 | 16.4 | 28.1 | d1 | completed |
| sqlglot__w6728_6679 | 4 | composite4 | 13 | mini54_r4 | model_failure | functional_fail | 0.6 | 3/5 | 0 | 0 | Submitted | 1 | 36 | 0.200342 | 1026378 | 13295 | 110.3 | 85.39 | 24.55 | 28.0 | d1 | completed |
| sqlglot__w6728_6679 | 4 | composite4 | 13 | mini54_r5 | model_failure | functional_fail | 0.2 | 1/5 | 0 | 0 | Submitted | 1 | 20 | 0.099348 | 417674 | 5653 | 53.8 | 39.35 | 14.3 | 29.2 | d1 | completed |
| sqlglot__w6728_6679 | 4 | composite4 | 13 | mini54_r6 | model_failure | functional_fail | 0.8 | 4/5 | 0 | 0 | Submitted | 1 | 17 | 0.118026 | 333408 | 6875 | 57.6 | 43.74 | 13.68 | 28.1 | d1 | completed |
| sqlglot__w6728_6679 | 4 | composite4 | 13 | mini54_r7 | model_failure | functional_fail | 0.0 | 0/5 | 0 | 0 | Submitted | 1 | 27 | 0.159728 | 720570 | 10156 | 78.6 | 64.22 | 14.15 | 28.2 | d1 | completed |
| sqlglot__w6728_6679 | 4 | composite4 | 13 | mini54_r8 | model_failure | functional_fail | 0.6 | 3/5 | 0 | 0 | Submitted | 1 | 21 | 0.111498 | 442097 | 7124 | 60.8 | 43.69 | 16.95 | 29.5 | d1 | completed |
| sqlglot__w6768_6761 | 8 | composite8 | 2 | mini54_r1 | model_failure | fail_and_regression | 0.0 | 1/4 | 686 | 34 | Submitted | 1 | 21 | 0.186423 | 629209 | 7123 | 57.6 | 45.12 | 12.31 | 87.0 | d1 | completed |
| sqlglot__w6768_6761 | 8 | composite8 | 2 | mini54_r2 | model_failure | fail_and_regression | 0.0 | 0/4 | 1 | 0 | Submitted | 1 | 36 | 0.275159 | 1091382 | 14287 | 111.0 | 81.17 | 29.44 | 34.8 | d1 | completed |
| sqlglot__w6768_6761 | 8 | composite8 | 2 | mini54_r3 | model_failure | fail_and_regression | 0.0 | 1/4 | 1 | 0 | Submitted | 1 | 27 | 0.140065 | 708336 | 7979 | 82.4 | 65.24 | 16.91 | 34.6 | d1 | completed |
| sqlglot__w6768_6761 | 8 | composite8 | 2 | mini54_r4 | model_failure | eval_timeout | 0.0 | 0/4 |  | 0 | Submitted | 1 | 27 | 0.123806 | 563671 | 7088 | 75.3 | 56.0 | 18.98 | 900.4 | d1 | completed |
| sqlglot__w6768_6761 | 8 | composite8 | 2 | mini54_r5 | model_failure | functional_fail | 0.25 | 1/4 | 0 | 0 | Submitted | 1 | 38 | 0.213798 | 1182958 | 14438 | 130.3 | 104.19 | 25.72 | 32.1 | d1 | completed |
| sqlglot__w6768_6761 | 8 | composite8 | 2 | mini54_r6 | model_failure | functional_fail | 0.0 | 0/4 | 0 | 0 | Submitted | 1 | 18 | 0.092858 | 379533 | 6593 | 56.3 | 46.4 | 9.72 | 32.5 | d1 | completed |
| sqlglot__w6768_6761 | 8 | composite8 | 2 | mini54_r7 | model_failure | empty_patch | 0.0 | 0/4 |  | 0 | RepeatedFormatError | 1 | 27 | 0.13037 | 758395 | 10019 | 79.3 | 67.55 | 11.52 |  | d1 | completed |
| sqlglot__w6768_6761 | 8 | composite8 | 2 | mini54_r8 | model_failure | functional_fail | 0.0 | 0/4 | 0 | 0 | Submitted | 1 | 24 | 0.10999 | 620112 | 8051 | 64.5 | 52.49 | 11.78 | 32.7 | d1 | completed |
| sqlglot__w6807_6814 | 6 | composite6 | 4 | mini54_r1 | model_failure | empty_patch | 0.0 | 0/6 |  | 0 | RepeatedFormatError | 1 | 31 | 0.158692 | 721220 | 6227 | 52.6 | 44.97 | 7.42 |  | d1 | completed |
| sqlglot__w6807_6814 | 6 | composite6 | 4 | mini54_r2 | model_failure | fail_and_regression | 0.0 | 0/6 | 31 | 0 | Submitted | 1 | 14 | 0.118752 | 288919 | 5888 | 38.9 | 33.62 | 5.15 | 22.1 | d1 | completed |
| sqlglot__w6807_6814 | 6 | composite6 | 4 | mini54_r3 | model_failure | fail_and_regression | 0.0 | 0/6 | 115 | 0 | Submitted | 1 | 24 | 0.18042 | 623006 | 7879 | 54.1 | 47.18 | 6.72 | 35.3 | d1 | completed |
| sqlglot__w6807_6814 | 6 | composite6 | 4 | mini54_r4 | model_failure | functional_fail | 0.0 | 0/6 | 0 | 0 | Submitted | 1 | 20 | 0.171092 | 526218 | 6635 | 48.9 | 41.57 | 7.24 | 18.8 | d1 | completed |
| sqlglot__w6807_6814 | 6 | composite6 | 4 | mini54_r5 | model_failure | functional_fail | 0.0 | 0/6 | 0 | 0 | Submitted | 1 | 17 | 0.085216 | 332308 | 6929 | 44.8 | 38.38 | 6.29 | 19.1 | d1 | completed |
| sqlglot__w6807_6814 | 6 | composite6 | 4 | mini54_r6 | model_failure | fail_and_regression | 0.0 | 0/6 | 658 | 33 | Submitted | 1 | 28 | 0.1294 | 601648 | 6648 | 59.7 | 52.19 | 7.34 | 33.6 | d1 | completed |
| sqlglot__w6807_6814 | 6 | composite6 | 4 | mini54_r7 | model_failure | empty_patch | 0.0 | 0/6 |  | 0 | RepeatedFormatError | 1 | 40 | 0.283158 | 1346927 | 12776 | 99.8 | 88.5 | 11.06 |  | d1 | completed |
| sqlglot__w6807_6814 | 6 | composite6 | 4 | mini54_r8 | model_failure | functional_fail | 0.0 | 0/6 | 0 | 0 | Submitted | 1 | 20 | 0.16058 | 520525 | 9011 | 61.3 | 52.51 | 8.66 | 18.6 | d1 | completed |
| sqlglot__w6987_6991 | 4 | composite4 | 3 | mini54_r1 | model_failure | fail_and_regression | 0.0 | 1/4 | 5 | 0 | Submitted | 1 | 16 | 0.090568 | 284226 | 7492 | 50.5 | 38.94 | 11.51 | 18.1 | d1 | completed |
| sqlglot__w6987_6991 | 4 | composite4 | 3 | mini54_r2 | model_failure | functional_fail | 0.25 | 1/4 | 0 | 0 | Submitted | 1 | 10 | 0.067881 | 147346 | 3894 | 31.9 | 24.0 | 7.79 | 17.7 | d1 | completed |
| sqlglot__w6987_6991 | 4 | composite4 | 3 | mini54_r3 | model_failure | regression | 0.0 | 4/4 | 1 | 0 | Submitted | 1 | 23 | 0.132894 | 487176 | 7591 | 56.2 | 45.72 | 10.37 | 18.2 | d1 | completed |
| sqlglot__w6987_6991 | 4 | composite4 | 3 | mini54_r4 | model_failure | fail_and_regression | 0.0 | 2/4 | 2 | 0 | Submitted | 1 | 17 | 0.122537 | 339324 | 6450 | 47.1 | 38.28 | 8.74 | 18.3 | d1 | completed |
| sqlglot__w6987_6991 | 4 | composite4 | 3 | mini54_r5 | model_failure | functional_fail | 0.25 | 1/4 | 0 | 0 | Submitted | 1 | 16 | 0.058793 | 236497 | 3336 | 31.2 | 25.84 | 5.25 | 19.1 | d1 | completed |
| sqlglot__w6987_6991 | 4 | composite4 | 3 | mini54_r6 | model_failure | functional_fail | 0.25 | 1/4 | 0 | 0 | Submitted | 1 | 13 | 0.052106 | 151844 | 5226 | 46.2 | 38.57 | 7.55 | 18.8 | d1 | completed |
| sqlglot__w6987_6991 | 4 | composite4 | 3 | mini54_r7 | model_failure | functional_fail | 0.0 | 0/4 | 0 | 0 | Submitted | 1 | 18 | 0.131028 | 405771 | 9032 | 60.7 | 53.32 | 7.24 | 18.5 | d1 | completed |
| sqlglot__w6987_6991 | 4 | composite4 | 3 | mini54_r8 | model_failure | functional_fail | 0.25 | 1/4 | 0 | 0 | Submitted | 1 | 14 | 0.069089 | 212794 | 7021 | 51.3 | 41.92 | 9.31 | 18.2 | d1 | completed |
| sqlglot__w7108_7115 | 4 | composite4 | 0 | mini54_r1 | model_failure | fail_and_regression | 0.0 | 4/8 | 18 | 0 | Submitted | 1 | 25 | 0.182905 | 512391 | 9491 | 60.7 | 49.84 | 10.61 | 27.0 | d1 | completed |
| sqlglot__w7108_7115 | 4 | composite4 | 0 | mini54_r2 | model_failure | fail_and_regression | 0.0 | 0/8 | 19 | 0 | Submitted | 1 | 36 | 0.199204 | 868738 | 11917 | 85.5 | 67.42 | 17.8 | 26.6 | d1 | completed |
| sqlglot__w7108_7115 | 4 | composite4 | 0 | mini54_r3 | model_failure | functional_fail | 0.125 | 1/8 | 0 | 0 | Submitted | 1 | 26 | 0.217194 | 638612 | 7018 | 59.1 | 48.01 | 10.84 | 25.4 | d1 | completed |
| sqlglot__w7108_7115 | 4 | composite4 | 0 | mini54_r4 | model_failure | fail_and_regression | 0.0 | 1/8 | 1 | 0 | Submitted | 1 | 21 | 0.135353 | 537233 | 10105 | 75.8 | 61.17 | 14.46 | 26.2 | d1 | completed |
| sqlglot__w7108_7115 | 4 | composite4 | 0 | mini54_r5 | model_failure | functional_fail | 0.625 | 5/8 | 0 | 0 | Submitted | 1 | 24 | 0.123165 | 471149 | 10001 | 73.5 | 62.04 | 11.27 | 24.2 | d1 | completed |
| sqlglot__w7108_7115 | 4 | composite4 | 0 | mini54_r6 | model_failure | fail_and_regression | 0.0 | 2/8 | 31 | 0 | Submitted | 1 | 28 | 0.145357 | 707558 | 7768 | 70.3 | 57.24 | 12.81 | 27.2 | d1 | completed |
| sqlglot__w7108_7115 | 4 | composite4 | 0 | mini54_r7 | model_failure | functional_fail | 0.125 | 1/8 | 0 | 0 | Submitted | 1 | 18 | 0.103516 | 392853 | 6300 | 52.0 | 40.55 | 11.26 | 24.3 | d1 | completed |
| sqlglot__w7108_7115 | 4 | composite4 | 0 | mini54_r8 | model_failure | fail_and_regression | 0.0 | 2/8 | 2 | 0 | Submitted | 1 | 28 | 0.127793 | 672119 | 8293 | 69.8 | 53.42 | 16.15 | 25.1 | d1 | completed |
| sqlglot__w7792_7794 | 6 | composite6 | 9 | mini54_r1 | model_failure | functional_fail | 0.0 | 0/8 | 0 | 0 | Submitted | 1 | 20 | 0.15682 | 583520 | 7065 | 57.1 | 43.5 | 13.43 | 26.9 | d1 | completed |
| sqlglot__w7792_7794 | 6 | composite6 | 9 | mini54_r2 | model_failure | functional_fail | 0.25 | 2/8 | 0 | 0 | Submitted | 1 | 23 | 0.151398 | 661960 | 6054 | 56.0 | 43.09 | 12.66 | 24.3 | d1 | completed |
| sqlglot__w7792_7794 | 6 | composite6 | 9 | mini54_r3 | model_failure | fail_and_regression | 0.0 | 1/8 | 2 | 0 | Submitted | 1 | 19 | 0.171807 | 588294 | 6067 | 50.6 | 40.39 | 10.02 | 25.3 | d1 | completed |
| sqlglot__w7792_7794 | 6 | composite6 | 9 | mini54_r4 | model_failure | empty_patch | 0.0 | 0/8 |  | 0 | RepeatedFormatError | 1 | 21 | 0.123357 | 516697 | 8270 | 59.6 | 52.43 | 6.97 |  | d1 | completed |
| sqlglot__w7792_7794 | 6 | composite6 | 9 | mini54_r5 | model_failure | fail_and_regression | 0.0 | 1/8 | 2 | 0 | Submitted | 1 | 26 | 0.160275 | 663097 | 9450 | 79.7 | 67.19 | 12.26 | 24.4 | d1 | completed |
| sqlglot__w7792_7794 | 6 | composite6 | 9 | mini54_r6 | model_failure | fail_and_regression | 0.0 | 0/8 | 1 | 0 | Submitted | 1 | 19 | 0.109969 | 497849 | 6113 | 57.5 | 42.45 | 14.87 | 26.7 | d1 | completed |
| sqlglot__w7792_7794 | 6 | composite6 | 9 | mini54_r7 | model_failure | functional_fail | 0.0 | 0/8 | 0 | 0 | Submitted | 1 | 45 | 0.229459 | 1563428 | 9457 | 139.3 | 83.84 | 54.93 | 27.0 | d1 | completed |
| sqlglot__w7792_7794 | 6 | composite6 | 9 | mini54_r8 | model_failure | fail_and_regression | 0.0 | 1/8 | 6 | 0 | Submitted | 1 | 30 | 0.122069 | 885213 | 5950 | 666.6 | 655.43 | 10.93 | 26.8 | d1 | completed |
| sqlglot__w8208_8202 | 4 | composite4 | 8 | mini54_r1 | model_failure | fail_and_regression | 0.0 | 0/5 | 2 | 0 | Submitted | 1 | 22 | 0.16799 | 677387 | 6786 | 60.0 | 45.08 | 14.77 | 18.1 | d1 | completed |
| sqlglot__w8208_8202 | 4 | composite4 | 8 | mini54_r2 | model_failure | functional_fail | 0.2 | 1/5 | 0 | 0 | Submitted | 1 | 14 | 0.093961 | 320023 | 5659 | 45.3 | 31.22 | 13.94 | 17.6 | d1 | completed |
| sqlglot__w8208_8202 | 4 | composite4 | 8 | mini54_r3 | model_failure | fail_and_regression | 0.0 | 2/5 | 2 | 0 | Submitted | 1 | 22 | 0.199279 | 650406 | 7868 | 68.7 | 46.83 | 21.71 | 18.3 | d1 | completed |
| sqlglot__w8208_8202 | 4 | composite4 | 8 | mini54_r4 | model_failure | fail_and_regression | 0.0 | 0/5 | 2 | 0 | Submitted | 1 | 16 | 0.169742 | 384319 | 7828 | 50.4 | 39.31 | 10.98 | 18.8 | d1 | completed |
| sqlglot__w8208_8202 | 4 | composite4 | 8 | mini54_r5 | model_failure | fail_and_regression | 0.0 | 0/5 | 1 | 0 | Submitted | 1 | 21 | 0.126349 | 638991 | 5775 | 66.2 | 50.46 | 15.59 | 18.4 | d1 | completed |
| sqlglot__w8208_8202 | 4 | composite4 | 8 | mini54_r6 | model_failure | fail_and_regression | 0.0 | 0/5 | 2 | 0 | Submitted | 1 | 27 | 0.136724 | 635200 | 6178 | 61.0 | 49.88 | 10.98 | 17.9 | d1 | completed |
| sqlglot__w8208_8202 | 4 | composite4 | 8 | mini54_r7 | model_failure | fail_and_regression | 0.0 | 0/5 | 9 | 0 | Submitted | 1 | 18 | 0.108006 | 438098 | 6784 | 55.8 | 44.55 | 11.08 | 17.1 | d1 | completed |
| sqlglot__w8208_8202 | 4 | composite4 | 8 | mini54_r8 | model_failure | fail_and_regression | 0.0 | 3/5 | 4 | 0 | Submitted | 1 | 26 | 0.168614 | 813814 | 5998 | 78.0 | 51.7 | 26.1 | 18.7 | d1 | completed |
| sqlglot__w8667_8674 | 8 | composite8 | 5 | mini54_r1 | model_failure | fail_and_regression | 0.0 | 1/12 | 2 | 0 | Submitted | 1 | 18 | 0.122264 | 434039 | 5061 | 35.6 | 30.56 | 4.96 | 26.5 | d1 | completed |
| sqlglot__w8667_8674 | 8 | composite8 | 5 | mini54_r2 | model_failure | empty_patch | 0.0 | 0/12 |  | 0 | RepeatedFormatError | 1 | 37 | 0.344274 | 1541960 | 9999 | 77.8 | 64.19 | 13.32 |  | d1 | completed |
| sqlglot__w8667_8674 | 8 | composite8 | 5 | mini54_r3 | model_failure | empty_patch | 0.0 | 0/12 |  | 0 | RepeatedFormatError | 1 | 31 | 0.199749 | 1021410 | 5812 | 53.8 | 44.36 | 9.26 |  | d1 | completed |
| sqlglot__w8667_8674 | 8 | composite8 | 5 | mini54_r4 | model_failure | empty_patch | 0.0 | 0/12 |  | 0 | RepeatedFormatError | 1 | 30 | 0.198323 | 886446 | 7157 | 56.4 | 47.23 | 9.0 |  | d1 | completed |
| sqlglot__w8667_8674 | 8 | composite8 | 5 | mini54_r5 | model_failure | fail_and_regression | 0.0 | 2/12 | 7 | 0 | Submitted | 1 | 31 | 0.266938 | 1277803 | 8961 | 74.2 | 62.64 | 11.32 | 27.7 | d1 | completed |
| sqlglot__w8667_8674 | 8 | composite8 | 5 | mini54_r6 | model_failure | fail_and_regression | 0.0 | 3/12 | 20 | 0 | Submitted | 1 | 18 | 0.141783 | 516641 | 6230 | 47.6 | 39.66 | 7.87 | 25.9 | d1 | completed |
| sqlglot__w8667_8674 | 8 | composite8 | 5 | mini54_r7 | model_failure | fail_and_regression | 0.0 | 1/12 | 11 | 0 | Submitted | 1 | 14 | 0.128497 | 425116 | 4439 | 37.0 | 29.6 | 7.26 | 28.4 | d1 | completed |
| sqlglot__w8667_8674 | 8 | composite8 | 5 | mini54_r8 | model_failure | fail_and_regression | 0.0 | 4/12 | 49 | 0 | Submitted | 1 | 14 | 0.1001 | 438328 | 5680 | 42.3 | 35.88 | 6.29 | 29.1 | d1 | completed |
| sqlglot__w8679_8682 | 6 | composite6 | 1 | mini54_r1 | model_failure | fail_and_regression | 0.0 | 0/8 | 7 | 0 | Submitted | 1 | 25 | 0.232615 | 862188 | 9643 | 70.1 | 58.14 | 11.78 | 32.9 | d1 | completed |
| sqlglot__w8679_8682 | 6 | composite6 | 1 | mini54_r2 | model_failure | fail_and_regression | 0.0 | 0/8 | 915 | 34 | Submitted | 1 | 28 | 0.200578 | 868581 | 7026 | 60.0 | 49.76 | 10.02 | 111.2 | d1 | completed |
| sqlglot__w8679_8682 | 6 | composite6 | 1 | mini54_r3 | model_failure | fail_and_regression | 0.0 | 0/8 | 1 | 0 | Submitted | 1 | 15 | 0.111466 | 414811 | 5847 | 48.1 | 36.38 | 11.62 | 33.3 | d1 | completed |
| sqlglot__w8679_8682 | 6 | composite6 | 1 | mini54_r4 | model_failure | fail_and_regression | 0.0 | 2/8 | 26 | 0 | Submitted | 1 | 26 | 0.165246 | 1037150 | 6446 | 686.8 | 665.97 | 20.62 | 32.1 | d1 | completed |
| sqlglot__w8679_8682 | 6 | composite6 | 1 | mini54_r5 | model_failure | fail_and_regression | 0.0 | 1/8 | 15 | 0 | Submitted | 1 | 49 | 0.349418 | 2331060 | 17424 | 149.8 | 127.88 | 21.45 | 32.7 | d1 | completed |
| sqlglot__w8679_8682 | 6 | composite6 | 1 | mini54_r6 | model_failure | functional_fail | 0.25 | 2/8 | 0 | 0 | Submitted | 1 | 28 | 0.218655 | 1295826 | 16002 | 110.9 | 95.25 | 15.36 | 32.5 | d1 | completed |
| sqlglot__w8679_8682 | 6 | composite6 | 1 | mini54_r7 | model_failure | empty_patch | 0.0 | 0/8 |  | 0 | RepeatedFormatError | 1 | 39 | 0.237821 | 1533876 | 10999 | 101.0 | 86.27 | 14.39 |  | d1 | completed |
| sqlglot__w8679_8682 | 6 | composite6 | 1 | mini54_r8 | model_failure | fail_and_regression | 0.0 | 0/8 | 8 | 0 | Submitted | 1 | 22 | 0.162165 | 778112 | 11744 | 88.4 | 73.26 | 14.9 | 35.3 | d1 | completed |
| sqlglot__w8778_8788 | 5 | composite5 | 10 | mini54_r1 | model_failure | functional_fail | 0.0 | 0/13 | 0 | 0 | Submitted | 1 | 26 | 0.181845 | 663017 | 5463 | 225.8 | 36.58 | 189.0 | 184.6 | d1 | completed |
| sqlglot__w8778_8788 | 5 | composite5 | 10 | mini54_r2 | model_failure | empty_patch | 0.0 | 0/13 |  | 0 | RepeatedFormatError | 1 | 20 | 0.14715 | 532080 | 6904 | 155.9 | 43.34 | 112.36 |  | d1 | completed |
| sqlglot__w8778_8788 | 5 | composite5 | 10 | mini54_r3 | model_failure | fail_and_regression | 0.0 | 2/13 | 1 | 0 | Submitted | 1 | 24 | 0.187187 | 772844 | 7296 | 67.9 | 57.92 | 9.72 | 34.8 | d1 | completed |
| sqlglot__w8778_8788 | 5 | composite5 | 10 | mini54_r4 | model_failure | functional_fail | 0.0 | 0/13 | 0 | 0 | Submitted | 1 | 21 | 0.129453 | 661579 | 6060 | 55.4 | 41.63 | 13.6 | 201.3 | d1 | completed |
| sqlglot__w8778_8788 | 5 | composite5 | 10 | mini54_r5 | model_failure | fail_and_regression | 0.0 | 0/13 | 4 | 0 | Submitted | 1 | 24 | 0.111724 | 632815 | 6895 | 422.2 | 48.0 | 374.03 | 190.6 | d1 | completed |
| sqlglot__w8778_8788 | 5 | composite5 | 10 | mini54_r6 | model_failure | fail_and_regression | 0.0 | 1/13 | 499 | 0 | Submitted | 1 | 17 | 0.093347 | 545873 | 5340 | 47.2 | 38.86 | 8.16 | 421.4 | d1 | completed |
| sqlglot__w8778_8788 | 5 | composite5 | 10 | mini54_r7 | model_failure | fail_and_regression | 0.0 | 3/13 | 1 | 0 | Submitted | 1 | 42 | 0.210259 | 1467429 | 10707 | 105.5 | 75.09 | 30.01 | 35.9 | d1 | completed |
| sqlglot__w8778_8788 | 5 | composite5 | 10 | mini54_r8 | model_failure | functional_fail | 0.0769 | 1/13 | 0 | 0 | Submitted | 1 | 23 | 0.107059 | 595339 | 7938 | 56.9 | 46.79 | 9.96 | 170.8 | d1 | completed |
| sqlglot__w8795_8694 | 5 | composite5 | 12 | mini54_r1 | model_failure | empty_patch | 0.0 | 0/7 |  | 0 | RepeatedFormatError | 1 | 46 | 0.313032 | 1487705 | 11619 | 100.1 | 84.75 | 15.05 |  | d1 | completed |
| sqlglot__w8795_8694 | 5 | composite5 | 12 | mini54_r2 | model_failure | empty_patch | 0.0 | 0/7 |  | 0 | RepeatedFormatError | 1 | 31 | 0.184661 | 932590 | 9928 | 73.9 | 66.07 | 7.63 |  | d1 | completed |
| sqlglot__w8795_8694 | 5 | composite5 | 12 | mini54_r3 | model_failure | functional_fail | 0.0 | 0/7 | 0 | 0 | Submitted | 1 | 30 | 0.294453 | 1017860 | 6809 | 58.5 | 48.47 | 9.78 | 27.5 | d1 | completed |
| sqlglot__w8795_8694 | 5 | composite5 | 12 | mini54_r4 | model_failure | empty_patch | 0.0 | 0/7 |  | 0 | RepeatedFormatError | 1 | 31 | 0.233309 | 1299519 | 7891 | 75.2 | 65.94 | 9.08 |  | d1 | completed |
| sqlglot__w8795_8694 | 5 | composite5 | 12 | mini54_r5 | model_failure | functional_fail | 0.1429 | 1/7 | 0 | 0 | Submitted | 1 | 33 | 0.142698 | 659218 | 6344 | 74.2 | 58.37 | 15.58 | 28.2 | d1 | completed |
| sqlglot__w8795_8694 | 5 | composite5 | 12 | mini54_r6 | model_failure | empty_patch | 0.0 | 0/7 |  | 0 | RepeatedFormatError | 1 | 34 | 0.212338 | 1173247 | 7073 | 81.2 | 69.46 | 11.54 |  | d1 | completed |
| sqlglot__w8795_8694 | 5 | composite5 | 12 | mini54_r7 | model_failure | fail_and_regression | 0.0 | 1/7 | 1 | 0 | Submitted | 1 | 44 | 0.220933 | 1539453 | 7219 | 88.2 | 73.21 | 14.65 | 26.6 | d1 | completed |
| sqlglot__w8795_8694 | 5 | composite5 | 12 | mini54_r8 | model_failure | functional_fail | 0.0 | 0/7 | 0 | 0 | Submitted | 1 | 31 | 0.098942 | 615173 | 3923 | 52.8 | 42.86 | 9.75 | 28.1 | d1 | completed |
| sqlglot__w8874_8859 | 4 | composite4 | 11 | mini54_r1 | model_failure | empty_patch | 0.0 | 0/5 |  | 0 | RepeatedFormatError | 1 | 24 | 0.180038 | 583207 | 7016 | 50.7 | 41.36 | 9.15 |  | d1 | completed |
| sqlglot__w8874_8859 | 4 | composite4 | 11 | mini54_r2 | model_failure | functional_fail | 0.2 | 1/5 | 0 | 0 | Submitted | 1 | 21 | 0.163572 | 557972 | 8638 | 98.8 | 53.15 | 45.37 | 43.8 | d1 | completed |
| sqlglot__w8874_8859 | 4 | composite4 | 11 | mini54_r3 | model_failure | fail_and_regression | 0.0 | 1/5 | 103 | 0 | Submitted | 1 | 22 | 0.183454 | 630300 | 10179 | 66.0 | 50.12 | 15.67 | 86.1 | d1 | completed |
| sqlglot__w8874_8859 | 4 | composite4 | 11 | mini54_r4 | model_failure | fail_and_regression | 0.0 | 1/5 | 6 | 0 | Submitted | 1 | 47 | 0.331208 | 1700490 | 12757 | 118.7 | 86.57 | 31.65 | 45.9 | d1 | completed |
| sqlglot__w8874_8859 | 4 | composite4 | 11 | mini54_r5 | model_failure | functional_fail | 0.2 | 1/5 | 0 | 0 | Submitted | 1 | 29 | 0.169151 | 773353 | 7888 | 75.6 | 56.29 | 19.04 | 41.9 | d1 | completed |
| sqlglot__w8874_8859 | 4 | composite4 | 11 | mini54_r6 | model_failure | functional_fail | 0.4 | 2/5 | 0 | 0 | Submitted | 1 | 24 | 0.14788 | 669172 | 6355 | 82.5 | 43.37 | 38.89 | 41.1 | d1 | completed |
| sqlglot__w8874_8859 | 4 | composite4 | 11 | mini54_r7 | model_failure | fail_and_regression | 0.0 | 2/5 | 6 | 0 | Submitted | 1 | 25 | 0.125172 | 785334 | 7734 | 67.4 | 52.17 | 14.95 | 43.0 | d1 | completed |
| sqlglot__w8874_8859 | 4 | composite4 | 11 | mini54_r8 | model_failure | functional_fail | 0.2 | 1/5 | 0 | 0 | Submitted | 1 | 32 | 0.166855 | 972975 | 8725 | 130.1 | 60.62 | 69.22 | 42.9 | d1 | completed |
| sqlglot__w9020_9024 | 3 | composite3 | 6 | mini54_r1 | model_failure | eval_timeout | 0.0 | 0/7 |  | 0 | Submitted | 1 | 16 | 0.083387 | 307990 | 5449 | 36.5 | 30.71 | 5.7 | 900.3 | d1 | completed |
| sqlglot__w9020_9024 | 3 | composite3 | 6 | mini54_r2 | model_failure | fail_and_regression | 0.0 | 0/7 | 23 | 0 | Submitted | 1 | 18 | 0.134378 | 460180 | 10673 | 67.4 | 58.18 | 9.14 | 32.9 | d1 | completed |
| sqlglot__w9020_9024 | 3 | composite3 | 6 | mini54_r3 | model_failure | fail_and_regression | 0.0 | 0/7 | 6 | 0 | Submitted | 1 | 18 | 0.08941 | 430733 | 7028 | 54.3 | 45.79 | 8.36 | 27.7 | d1 | completed |
| sqlglot__w9020_9024 | 3 | composite3 | 6 | mini54_r4 | model_failure | functional_fail | 0.0 | 0/7 | 0 | 0 | Submitted | 1 | 23 | 0.114786 | 626741 | 8799 | 66.3 | 53.77 | 12.36 | 28.1 | d1 | completed |
| sqlglot__w9020_9024 | 3 | composite3 | 6 | mini54_r5 | model_failure | fail_and_regression | 0.0 | 1/7 | 2 | 0 | Submitted | 1 | 33 | 0.122422 | 711567 | 7648 | 67.7 | 57.41 | 10.09 | 28.9 | d1 | completed |
| sqlglot__w9020_9024 | 3 | composite3 | 6 | mini54_r6 | model_failure | fail_and_regression | 0.0 | 0/7 | 3 | 0 | Submitted | 1 | 30 | 0.124357 | 875548 | 6975 | 65.3 | 51.72 | 13.4 | 28.6 | d1 | completed |
| sqlglot__w9020_9024 | 3 | composite3 | 6 | mini54_r7 | model_failure | functional_fail | 0.1429 | 1/7 | 0 | 0 | Submitted | 1 | 23 | 0.097104 | 546516 | 7527 | 57.5 | 49.29 | 8.09 | 27.6 | d1 | completed |
| sqlglot__w9020_9024 | 3 | composite3 | 6 | mini54_r8 | model_failure | empty_patch | 0.0 | 0/7 |  | 0 | RepeatedFormatError | 1 | 40 | 0.168885 | 1217952 | 10721 | 99.3 | 74.6 | 24.43 |  | d1 | completed |

## Tasks on which the models differ

none

## Patches to review by hand

- sqlglot__w7108_7115__mini54_r1: category fail_and_regression
- sqlglot__w7108_7115__mini54_r2: category fail_and_regression
- sqlglot__w7108_7115__mini54_r3: category functional_fail
- sqlglot__w7108_7115__mini54_r4: category fail_and_regression
- sqlglot__w7108_7115__mini54_r5: category functional_fail
- sqlglot__w7108_7115__mini54_r6: category fail_and_regression
- sqlglot__w7108_7115__mini54_r7: category functional_fail
- sqlglot__w7108_7115__mini54_r8: category fail_and_regression
- sqlglot__w8679_8682__mini54_r1: category fail_and_regression
- sqlglot__w8679_8682__mini54_r2: category fail_and_regression
- sqlglot__w8679_8682__mini54_r3: category fail_and_regression
- sqlglot__w8679_8682__mini54_r4: category fail_and_regression
- sqlglot__w8679_8682__mini54_r5: category fail_and_regression
- sqlglot__w8679_8682__mini54_r6: category functional_fail
- sqlglot__w8679_8682__mini54_r7: category empty_patch; exit status RepeatedFormatError
- sqlglot__w8679_8682__mini54_r8: category fail_and_regression
- sqlglot__w6768_6761__mini54_r1: category fail_and_regression
- sqlglot__w6768_6761__mini54_r2: category fail_and_regression
- sqlglot__w6768_6761__mini54_r3: category fail_and_regression
- sqlglot__w6768_6761__mini54_r4: category eval_timeout
- sqlglot__w6768_6761__mini54_r5: category functional_fail
- sqlglot__w6768_6761__mini54_r6: category functional_fail
- sqlglot__w6768_6761__mini54_r7: category empty_patch; exit status RepeatedFormatError
- sqlglot__w6768_6761__mini54_r8: category functional_fail
- sqlglot__w6987_6991__mini54_r1: category fail_and_regression
- sqlglot__w6987_6991__mini54_r2: category functional_fail
- sqlglot__w6987_6991__mini54_r3: category regression
- sqlglot__w6987_6991__mini54_r4: category fail_and_regression
- sqlglot__w6987_6991__mini54_r5: category functional_fail
- sqlglot__w6987_6991__mini54_r6: category functional_fail
- sqlglot__w6987_6991__mini54_r7: category functional_fail
- sqlglot__w6987_6991__mini54_r8: category functional_fail
- sqlglot__w6807_6814__mini54_r1: category empty_patch; exit status RepeatedFormatError
- sqlglot__w6807_6814__mini54_r2: category fail_and_regression
- sqlglot__w6807_6814__mini54_r3: category fail_and_regression
- sqlglot__w6807_6814__mini54_r4: category functional_fail
- sqlglot__w6807_6814__mini54_r5: category functional_fail
- sqlglot__w6807_6814__mini54_r6: category fail_and_regression
- sqlglot__w6807_6814__mini54_r7: category empty_patch; exit status RepeatedFormatError
- sqlglot__w6807_6814__mini54_r8: category functional_fail
- sqlglot__w8667_8674__mini54_r1: category fail_and_regression
- sqlglot__w8667_8674__mini54_r2: category empty_patch; exit status RepeatedFormatError
- sqlglot__w8667_8674__mini54_r3: category empty_patch; exit status RepeatedFormatError
- sqlglot__w8667_8674__mini54_r4: category empty_patch; exit status RepeatedFormatError
- sqlglot__w8667_8674__mini54_r5: category fail_and_regression
- sqlglot__w8667_8674__mini54_r6: category fail_and_regression
- sqlglot__w8667_8674__mini54_r7: category fail_and_regression
- sqlglot__w8667_8674__mini54_r8: category fail_and_regression
- sqlglot__w9020_9024__mini54_r1: category eval_timeout
- sqlglot__w9020_9024__mini54_r2: category fail_and_regression
- sqlglot__w9020_9024__mini54_r3: category fail_and_regression
- sqlglot__w9020_9024__mini54_r4: category functional_fail
- sqlglot__w9020_9024__mini54_r5: category fail_and_regression
- sqlglot__w9020_9024__mini54_r6: category fail_and_regression
- sqlglot__w9020_9024__mini54_r7: category functional_fail
- sqlglot__w9020_9024__mini54_r8: category empty_patch; exit status RepeatedFormatError
- sqlglot__w6650_6671__mini54_r1: category fail_and_regression
- sqlglot__w6650_6671__mini54_r2: category fail_and_regression
- sqlglot__w6650_6671__mini54_r3: category fail_and_regression
- sqlglot__w6650_6671__mini54_r4: category fail_and_regression
- sqlglot__w6650_6671__mini54_r5: category fail_and_regression
- sqlglot__w6650_6671__mini54_r6: category fail_and_regression
- sqlglot__w6650_6671__mini54_r7: category fail_and_regression
- sqlglot__w6650_6671__mini54_r8: category empty_patch; exit status RepeatedFormatError
- sqlglot__w8208_8202__mini54_r1: category fail_and_regression
- sqlglot__w8208_8202__mini54_r2: category functional_fail
- sqlglot__w8208_8202__mini54_r3: category fail_and_regression
- sqlglot__w8208_8202__mini54_r4: category fail_and_regression
- sqlglot__w8208_8202__mini54_r5: category fail_and_regression
- sqlglot__w8208_8202__mini54_r6: category fail_and_regression
- sqlglot__w8208_8202__mini54_r7: category fail_and_regression
- sqlglot__w8208_8202__mini54_r8: category fail_and_regression
- sqlglot__w7792_7794__mini54_r1: category functional_fail
- sqlglot__w7792_7794__mini54_r2: category functional_fail
- sqlglot__w7792_7794__mini54_r3: category fail_and_regression
- sqlglot__w7792_7794__mini54_r4: category empty_patch; exit status RepeatedFormatError
- sqlglot__w7792_7794__mini54_r5: category fail_and_regression
- sqlglot__w7792_7794__mini54_r6: category fail_and_regression
- sqlglot__w7792_7794__mini54_r7: category functional_fail
- sqlglot__w7792_7794__mini54_r8: category fail_and_regression
- sqlglot__w8778_8788__mini54_r1: category functional_fail
- sqlglot__w8778_8788__mini54_r2: category empty_patch; exit status RepeatedFormatError
- sqlglot__w8778_8788__mini54_r3: category fail_and_regression
- sqlglot__w8778_8788__mini54_r4: category functional_fail
- sqlglot__w8778_8788__mini54_r5: category fail_and_regression
- sqlglot__w8778_8788__mini54_r6: category fail_and_regression
- sqlglot__w8778_8788__mini54_r7: category fail_and_regression
- sqlglot__w8778_8788__mini54_r8: category functional_fail
- sqlglot__w8874_8859__mini54_r1: category empty_patch; exit status RepeatedFormatError
- sqlglot__w8874_8859__mini54_r2: category functional_fail
- sqlglot__w8874_8859__mini54_r3: category fail_and_regression
- sqlglot__w8874_8859__mini54_r4: category fail_and_regression
- sqlglot__w8874_8859__mini54_r5: category functional_fail
- sqlglot__w8874_8859__mini54_r6: category functional_fail
- sqlglot__w8874_8859__mini54_r7: category fail_and_regression
- sqlglot__w8874_8859__mini54_r8: category functional_fail
- sqlglot__w8795_8694__mini54_r1: category empty_patch; exit status RepeatedFormatError
- sqlglot__w8795_8694__mini54_r2: category empty_patch; exit status RepeatedFormatError
- sqlglot__w8795_8694__mini54_r3: category functional_fail
- sqlglot__w8795_8694__mini54_r4: category empty_patch; exit status RepeatedFormatError
- sqlglot__w8795_8694__mini54_r5: category functional_fail
- sqlglot__w8795_8694__mini54_r6: category empty_patch; exit status RepeatedFormatError
- sqlglot__w8795_8694__mini54_r7: category fail_and_regression
- sqlglot__w8795_8694__mini54_r8: category functional_fail
- sqlglot__w6728_6679__mini54_r1: category fail_and_regression
- sqlglot__w6728_6679__mini54_r2: category functional_fail
- sqlglot__w6728_6679__mini54_r3: category functional_fail
- sqlglot__w6728_6679__mini54_r4: category functional_fail
- sqlglot__w6728_6679__mini54_r5: category functional_fail
- sqlglot__w6728_6679__mini54_r6: category functional_fail
- sqlglot__w6728_6679__mini54_r7: category functional_fail
- sqlglot__w6728_6679__mini54_r8: category functional_fail

## Measured

- Max overlapping shards: 14; max overlapping agents: 12
- First shard start 2026-12-29T05:52:19Z, last shard end 2026-12-29T06:36:55Z: 2675 s
- Shard time: sum 18708 s, longest 2675 s
- Preparation (sum over shards): environment 578.1 s, base images 390.3 s, task images 44.8 s, reference checks 363.7 s
- API cost estimate: runs $17.619125, pre-launch model checks $0.001242; sum of run budgets $67.2
- Shard time runs from the start of environment preparation to the shard's last step; runner queueing, checkout and the plan/precheck/aggregate jobs are not included. Overlap is computed from recorded start/end times.

## Shards

| tag | shard | n_tasks | n_slots_run | seconds | cpus | mem_gb | env_seconds | base_image_seconds | task_image_seconds | reference_check_seconds | base_builds | base_reuses | freeze_ok | disk_free_gb_end |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| d1 | 0 | 1 | 8 | 1015 | 4 | 15.6 | 42.3 | 35.2 | 3.9 | 23.9 | 1 | 0 | True | 87.8 |
| d1 | 1 | 1 | 8 | 1930 | 4 | 15.6 | 38.3 | 32.3 | 4.0 | 28.1 | 1 | 0 | True | 87.8 |
| d1 | 2 | 1 | 8 | 2133 | 4 | 15.6 | 52.4 | 33.8 | 4.3 | 33.3 | 1 | 0 | True | 87.8 |
| d1 | 3 | 1 | 8 | 734 | 4 | 15.3 | 41.0 | 23.2 | 1.9 | 17.9 | 1 | 0 | True | 91.2 |
| d1 | 4 | 1 | 8 | 846 | 4 | 15.3 | 35.3 | 20.6 | 2.0 | 17.4 | 1 | 0 | True | 91.2 |
| d1 | 5 | 1 | 8 | 796 | 4 | 15.3 | 37.3 | 20.7 | 2.0 | 25.6 | 1 | 0 | True | 91.2 |
| d1 | 6 | 1 | 8 | 1811 | 4 | 15.3 | 37.2 | 21.6 | 2.1 | 29.0 | 1 | 0 | True | 91.2 |
| d1 | 7 | 1 | 8 | 885 | 4 | 15.6 | 36.4 | 31.5 | 3.7 | 16.7 | 1 | 0 | True | 87.8 |
| d1 | 8 | 1 | 8 | 855 | 4 | 15.3 | 38.7 | 23.0 | 2.0 | 17.5 | 1 | 0 | True | 91.2 |
| d1 | 9 | 1 | 8 | 1656 | 4 | 15.6 | 47.6 | 30.8 | 4.3 | 26.6 | 1 | 0 | True | 87.8 |
| d1 | 10 | 1 | 8 | 2675 | 4 | 15.6 | 39.8 | 34.9 | 4.0 | 33.3 | 1 | 0 | True | 87.7 |
| d1 | 11 | 1 | 8 | 1360 | 4 | 15.6 | 47.3 | 30.9 | 4.4 | 39.4 | 1 | 0 | True | 87.8 |
| d1 | 12 | 1 | 8 | 982 | 4 | 15.3 | 39.4 | 21.8 | 2.0 | 26.3 | 1 | 0 | True | 91.2 |
| d1 | 13 | 1 | 8 | 1031 | 4 | 15.6 | 45.1 | 30.0 | 4.2 | 28.7 | 1 | 0 | True | 87.8 |
