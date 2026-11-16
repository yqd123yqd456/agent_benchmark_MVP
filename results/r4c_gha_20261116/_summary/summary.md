# GitHub Actions round r4c_gha_20261116

First real-model pilot of the 14 composite (multi-PR) development tasks: 14 tasks x mini54/Luna/Haiku = 42 runs, one task per shard. Development tasks; one run per model and task; limits and budgets are untested on these tasks.

Generated 2026-11-16T04:15:36Z; manifest `tasks/rounds/r4_composite_actions.json`; code ['ac8d19fdb4db9fd84a399f65024c01df9d8f9f3e']; grader ['1.4'].

## Completeness (not the workflow colour)

- Expected: 14 tasks x 3 conditions = 42 combinations (42 unique in the assignment)
- With a record: 42; with a valid model score: **42**
- Budget stops: none
- Infrastructure failures: none
- Missing: none
- Needs rerun: none; duplicate valid results: none
- Complete: **yes**

## Per model

| condition | model | expected | valid_scores | resolved | model_failure | mean_score_over_valid | budget_exceeded | infra_error | missing | ended_by_step_or_time_limit | exit_statuses | api_retry_log_lines | api_cost_usd_estimate | prompt_tokens | completion_tokens | agent_seconds | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mini54 | openai/gpt-5.4-mini | 14 | 14 | 1 | 13 | 0.1848 | 0 | 0 | 0 | 0 | {'RepeatedFormatError': 1, 'Submitted': 13} | 19 | 2.051715 | 11787680 | 124703 | 1284.3 | 1483.5 |
| luna | openai/gpt-6-luna | 14 | 14 | 8 | 6 | 0.6909 | 0 | 0 | 0 | 0 | {'Submitted': 14} | 22 | 0.543892 | 28126057 | 293971 | 4875.0 | 372.4 |
| haiku | anthropic/claude-haiku-5-5 | 14 | 14 | 13 | 1 | 0.9286 | 0 | 0 | 0 | 0 | {'Submitted': 14} | 0 | 1.218113 | 33771521 | 528326 | 4475.0 | 373.0 |

Infrastructure errors, budget stops and missing runs are not model failures. Estimates from litellm's price table and the token usage reported by the providers, including per-run access checks and every attempt. Not a provider invoice.

## Per tier (resolved / valid scores)

tier = compositeN, N = number of consecutive PRs in the task. A lower pass rate on larger groups does not by itself show harder reasoning.

| tier | mini54 | luna | haiku |
|---|---|---|---|
| composite3 | 0/1 | 0/1 | 1/1 |
| composite4 | 1/5 | 4/5 | 5/5 |
| composite5 | 0/2 | 0/2 | 2/2 |
| composite6 | 0/3 | 3/3 | 3/3 |
| composite8 | 0/3 | 1/3 | 2/3 |

## Per task and model

| instance_id | n_prs | tier | shard | condition | outcome | category | score | f2p | p2p_not_passed | unexpected_failures | exit_status | attempts | api_calls | cost_usd | prompt_tokens | completion_tokens | agent_seconds | model_query_seconds | tool_seconds | eval_seconds | tag | exit_reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sqlglot__w6650_6671 | 8 | composite8 | 0 | mini54 | model_failure | fail_and_regression | 0.0 | 1/4 | 4 | 0 | Submitted | 1 | 31 | 0.197398 | 1247604 | 13709 | 109.5 | 80.29 | 28.81 | 32.6 | d1 | completed |
| sqlglot__w6650_6671 | 8 | composite8 | 0 | luna | model_failure | functional_fail | 0.75 | 3/4 | 0 | 0 | Submitted | 1 | 48 | 0.045792 | 2212710 | 26662 | 383.4 | 334.41 | 48.33 | 27.7 | d1 | completed |
| sqlglot__w6650_6671 | 8 | composite8 | 0 | haiku | resolved | resolved | 1.0 | 4/4 | 0 | 0 | Submitted | 1 | 59 | 0.185167 | 4137386 | 68059 | 414.3 | 296.21 | 117.39 | 28.1 | d1 | completed |
| sqlglot__w6728_6679 | 4 | composite4 | 8 | mini54 | resolved | resolved | 1.0 | 5/5 | 0 | 0 | Submitted | 1 | 17 | 0.078725 | 336300 | 7298 | 51.4 | 42.66 | 8.45 | 21.0 | d1 | completed |
| sqlglot__w6728_6679 | 4 | composite4 | 8 | luna | resolved | resolved | 1.0 | 5/5 | 0 | 0 | Submitted | 1 | 20 | 0.012968 | 419415 | 9488 | 193.7 | 121.78 | 71.72 | 21.4 | d1 | completed |
| sqlglot__w6728_6679 | 4 | composite4 | 8 | haiku | resolved | resolved | 1.0 | 5/5 | 0 | 0 | Submitted | 1 | 16 | 0.011653 | 286218 | 11078 | 160.5 | 50.9 | 109.48 | 22.3 | d1 | completed |
| sqlglot__w6768_6761 | 8 | composite8 | 6 | mini54 | model_failure | eval_timeout | 0.0 | 0/4 |  | 0 | Submitted | 1 | 27 | 0.132867 | 667107 | 11427 | 96.6 | 73.93 | 22.44 | 900.3 | d1 | completed |
| sqlglot__w6768_6761 | 8 | composite8 | 6 | luna | resolved | resolved | 1.0 | 4/4 | 0 | 0 | Submitted | 1 | 28 | 0.027416 | 1174072 | 15875 | 207.2 | 184.06 | 22.82 | 21.7 | d1 | completed |
| sqlglot__w6768_6761 | 8 | composite8 | 6 | haiku | resolved | resolved | 1.0 | 4/4 | 0 | 0 | Submitted | 1 | 48 | 0.048004 | 2196587 | 34877 | 284.0 | 163.16 | 119.84 | 21.9 | d1 | completed |
| sqlglot__w6807_6814 | 6 | composite6 | 2 | mini54 | model_failure | fail_and_regression | 0.0 | 0/6 | 3 | 0 | Submitted | 1 | 23 | 0.14248 | 543198 | 8026 | 76.1 | 63.93 | 11.77 | 32.3 | d1 | completed |
| sqlglot__w6807_6814 | 6 | composite6 | 2 | luna | resolved | resolved | 1.0 | 6/6 | 0 | 0 | Submitted | 1 | 53 | 0.03401 | 1737065 | 19919 | 317.9 | 284.39 | 32.71 | 28.9 | d1 | completed |
| sqlglot__w6807_6814 | 6 | composite6 | 2 | haiku | resolved | resolved | 1.0 | 6/6 | 0 | 0 | Submitted | 1 | 54 | 0.064239 | 3002514 | 46292 | 340.0 | 208.23 | 131.21 | 28.5 | d1 | completed |
| sqlglot__w6987_6991 | 4 | composite4 | 13 | mini54 | model_failure | fail_and_regression | 0.0 | 3/4 | 5 | 0 | Submitted | 1 | 18 | 0.070072 | 332558 | 5730 | 49.9 | 40.84 | 8.93 | 18.0 | d1 | completed |
| sqlglot__w6987_6991 | 4 | composite4 | 13 | luna | resolved | resolved | 1.0 | 4/4 | 0 | 0 | Submitted | 1 | 16 | 0.010685 | 357919 | 6263 | 108.8 | 76.51 | 32.17 | 18.2 | d1 | completed |
| sqlglot__w6987_6991 | 4 | composite4 | 13 | haiku | resolved | resolved | 1.0 | 4/4 | 0 | 0 | Submitted | 1 | 13 | 0.008158 | 188692 | 7386 | 70.1 | 37.71 | 32.33 | 17.7 | d1 | completed |
| sqlglot__w7108_7115 | 4 | composite4 | 10 | mini54 | model_failure | functional_fail | 0.625 | 5/8 | 0 | 0 | Submitted | 1 | 13 | 0.057662 | 248907 | 4626 | 57.8 | 47.09 | 10.58 | 18.0 | d1 | completed |
| sqlglot__w7108_7115 | 4 | composite4 | 10 | luna | resolved | resolved | 1.0 | 8/8 | 0 | 0 | Submitted | 1 | 21 | 0.011211 | 377889 | 7753 | 109.2 | 95.78 | 13.27 | 18.1 | d1 | completed |
| sqlglot__w7108_7115 | 4 | composite4 | 10 | haiku | resolved | resolved | 1.0 | 8/8 | 0 | 0 | Submitted | 1 | 19 | 0.015798 | 438447 | 14071 | 134.1 | 74.77 | 59.28 | 18.5 | d1 | completed |
| sqlglot__w7792_7794 | 6 | composite6 | 4 | mini54 | model_failure | empty_patch | 0.0 | 0/8 |  | 0 | RepeatedFormatError | 1 | 71 | 0.434096 | 3081744 | 12868 | 254.1 | 231.55 | 21.83 |  | d1 | completed |
| sqlglot__w7792_7794 | 6 | composite6 | 4 | luna | resolved | resolved | 1.0 | 8/8 | 0 | 0 | Submitted | 1 | 51 | 0.058387 | 3370871 | 26178 | 440.5 | 368.49 | 71.5 | 17.4 | d1 | completed |
| sqlglot__w7792_7794 | 6 | composite6 | 4 | haiku | resolved | resolved | 1.0 | 8/8 | 0 | 0 | Submitted | 1 | 55 | 0.056248 | 2806247 | 36767 | 241.1 | 172.67 | 68.02 | 16.9 | d1 | completed |
| sqlglot__w8208_8202 | 4 | composite4 | 3 | mini54 | model_failure | functional_fail | 0.2 | 1/5 | 0 | 0 | Submitted | 1 | 29 | 0.162332 | 794029 | 10818 | 124.3 | 72.82 | 51.16 | 31.8 | d1 | completed |
| sqlglot__w8208_8202 | 4 | composite4 | 3 | luna | resolved | resolved | 1.0 | 5/5 | 0 | 0 | Submitted | 1 | 50 | 0.052937 | 2654984 | 33267 | 793.8 | 404.39 | 388.65 | 27.4 | d1 | completed |
| sqlglot__w8208_8202 | 4 | composite4 | 3 | haiku | resolved | resolved | 1.0 | 5/5 | 0 | 0 | Submitted | 1 | 29 | 0.034469 | 1005231 | 34200 | 269.0 | 153.05 | 115.65 | 28.0 | d1 | completed |
| sqlglot__w8667_8674 | 8 | composite8 | 7 | mini54 | model_failure | fail_and_regression | 0.0 | 0/12 | 138 | 0 | Submitted | 1 | 24 | 0.127359 | 718136 | 9359 | 79.5 | 67.64 | 11.42 | 147.0 | d1 | completed |
| sqlglot__w8667_8674 | 8 | composite8 | 7 | luna | model_failure | regression | 0.0 | 12/12 | 1 | 0 | Submitted | 1 | 60 | 0.06276 | 3598256 | 30273 | 540.3 | 379.36 | 160.15 | 38.7 | d1 | completed |
| sqlglot__w8667_8674 | 8 | composite8 | 7 | haiku | model_failure | regression | 0.0 | 12/12 | 1 | 0 | Submitted | 1 | 72 | 0.19298 | 4957863 | 54671 | 552.7 | 266.91 | 284.88 | 40.3 | d1 | completed |
| sqlglot__w8679_8682 | 6 | composite6 | 5 | mini54 | model_failure | fail_and_regression | 0.0 | 0/8 | 10 | 0 | Submitted | 1 | 25 | 0.11227 | 641799 | 7727 | 77.1 | 64.25 | 12.42 | 47.4 | d1 | completed |
| sqlglot__w8679_8682 | 6 | composite6 | 5 | luna | resolved | resolved | 1.0 | 8/8 | 0 | 0 | Submitted | 1 | 51 | 0.062045 | 3477818 | 29611 | 418.4 | 374.25 | 43.45 | 41.3 | d1 | completed |
| sqlglot__w8679_8682 | 6 | composite6 | 5 | haiku | resolved | resolved | 1.0 | 8/8 | 0 | 0 | Submitted | 1 | 51 | 0.153576 | 3498379 | 49629 | 348.9 | 222.56 | 125.81 | 39.8 | d1 | completed |
| sqlglot__w8778_8788 | 5 | composite5 | 11 | mini54 | model_failure | functional_fail | 0.0769 | 1/13 | 0 | 0 | Submitted | 1 | 18 | 0.082215 | 421793 | 5671 | 61.1 | 52.05 | 8.94 | 147.6 | d1 | completed |
| sqlglot__w8778_8788 | 5 | composite5 | 11 | luna | model_failure | functional_fail | 0.9231 | 12/13 | 0 | 0 | Submitted | 1 | 29 | 0.028553 | 1313043 | 15164 | 214.9 | 194.07 | 20.63 | 26.3 | d1 | completed |
| sqlglot__w8778_8788 | 5 | composite5 | 11 | haiku | resolved | resolved | 1.0 | 13/13 | 0 | 0 | Submitted | 1 | 46 | 0.038876 | 1695696 | 28538 | 425.2 | 146.08 | 278.83 | 26.2 | d1 | completed |
| sqlglot__w8795_8694 | 5 | composite5 | 1 | mini54 | model_failure | functional_fail | 0.1429 | 1/7 | 0 | 0 | Submitted | 1 | 24 | 0.144306 | 769096 | 6014 | 63.8 | 53.86 | 9.79 | 31.8 | d1 | completed |
| sqlglot__w8795_8694 | 5 | composite5 | 1 | luna | model_failure | fail_and_regression | 0.0 | 4/7 | 2 | 0 | Submitted | 1 | 84 | 0.082916 | 5106660 | 40267 | 664.5 | 565.08 | 98.24 | 32.5 | d1 | completed |
| sqlglot__w8795_8694 | 5 | composite5 | 1 | haiku | resolved | resolved | 1.0 | 7/7 | 0 | 0 | Submitted | 1 | 73 | 0.233265 | 4875985 | 63124 | 606.2 | 291.55 | 313.83 | 29.6 | d1 | completed |
| sqlglot__w8874_8859 | 4 | composite4 | 12 | mini54 | model_failure | functional_fail | 0.4 | 2/5 | 0 | 0 | Submitted | 1 | 33 | 0.18645 | 1223018 | 12705 | 98.2 | 80.53 | 17.48 | 25.8 | d1 | completed |
| sqlglot__w8874_8859 | 4 | composite4 | 12 | luna | model_failure | fail_and_regression | 0.0 | 4/5 | 1 | 0 | Submitted | 1 | 21 | 0.021975 | 819759 | 14039 | 219.3 | 154.59 | 64.51 | 25.8 | d1 | completed |
| sqlglot__w8874_8859 | 4 | composite4 | 12 | haiku | resolved | resolved | 1.0 | 5/5 | 0 | 0 | Submitted | 1 | 34 | 0.027815 | 1134839 | 19931 | 223.9 | 97.44 | 126.22 | 26.4 | d1 | completed |
| sqlglot__w9020_9024 | 3 | composite3 | 9 | mini54 | model_failure | functional_fail | 0.1429 | 1/7 | 0 | 0 | Submitted | 1 | 25 | 0.123483 | 762391 | 8725 | 84.9 | 73.06 | 11.66 | 29.9 | d1 | completed |
| sqlglot__w9020_9024 | 3 | composite3 | 9 | luna | model_failure | regression | 0.0 | 7/7 | 1 | 0 | Submitted | 1 | 39 | 0.032237 | 1505596 | 19212 | 263.1 | 244.03 | 18.73 | 27.0 | d1 | completed |
| sqlglot__w9020_9024 | 3 | composite3 | 9 | haiku | resolved | resolved | 1.0 | 7/7 | 0 | 0 | Submitted | 1 | 57 | 0.147865 | 3547437 | 59703 | 405.0 | 268.17 | 136.37 | 28.8 | d1 | completed |

## Tasks on which the models differ

- sqlglot__w6650_6671: {'mini54': 'fail_and_regression', 'luna': 'functional_fail', 'haiku': 'resolved'}
- sqlglot__w8795_8694: {'mini54': 'functional_fail', 'luna': 'fail_and_regression', 'haiku': 'resolved'}
- sqlglot__w6807_6814: {'mini54': 'fail_and_regression', 'luna': 'resolved', 'haiku': 'resolved'}
- sqlglot__w8208_8202: {'mini54': 'functional_fail', 'luna': 'resolved', 'haiku': 'resolved'}
- sqlglot__w7792_7794: {'mini54': 'empty_patch', 'luna': 'resolved', 'haiku': 'resolved'}
- sqlglot__w8679_8682: {'mini54': 'fail_and_regression', 'luna': 'resolved', 'haiku': 'resolved'}
- sqlglot__w6768_6761: {'mini54': 'eval_timeout', 'luna': 'resolved', 'haiku': 'resolved'}
- sqlglot__w9020_9024: {'mini54': 'functional_fail', 'luna': 'regression', 'haiku': 'resolved'}
- sqlglot__w7108_7115: {'mini54': 'functional_fail', 'luna': 'resolved', 'haiku': 'resolved'}
- sqlglot__w8778_8788: {'mini54': 'functional_fail', 'luna': 'functional_fail', 'haiku': 'resolved'}
- sqlglot__w8874_8859: {'mini54': 'functional_fail', 'luna': 'fail_and_regression', 'haiku': 'resolved'}
- sqlglot__w6987_6991: {'mini54': 'fail_and_regression', 'luna': 'resolved', 'haiku': 'resolved'}

## Patches to review by hand

- sqlglot__w6650_6671__mini54: category fail_and_regression
- sqlglot__w6650_6671__luna: category functional_fail
- sqlglot__w6650_6671__haiku: resolved here but not by every model
- sqlglot__w8795_8694__luna: category fail_and_regression
- sqlglot__w8795_8694__haiku: resolved here but not by every model
- sqlglot__w8795_8694__mini54: category functional_fail
- sqlglot__w6807_6814__haiku: resolved here but not by every model
- sqlglot__w6807_6814__mini54: category fail_and_regression
- sqlglot__w6807_6814__luna: resolved here but not by every model
- sqlglot__w8208_8202__mini54: category functional_fail
- sqlglot__w8208_8202__luna: resolved here but not by every model
- sqlglot__w8208_8202__haiku: resolved here but not by every model
- sqlglot__w7792_7794__luna: resolved here but not by every model
- sqlglot__w7792_7794__haiku: resolved here but not by every model
- sqlglot__w7792_7794__mini54: category empty_patch; exit status RepeatedFormatError
- sqlglot__w8679_8682__haiku: resolved here but not by every model
- sqlglot__w8679_8682__mini54: category fail_and_regression
- sqlglot__w8679_8682__luna: resolved here but not by every model
- sqlglot__w6768_6761__mini54: category eval_timeout
- sqlglot__w6768_6761__luna: resolved here but not by every model
- sqlglot__w6768_6761__haiku: resolved here but not by every model
- sqlglot__w8667_8674__luna: category regression
- sqlglot__w8667_8674__haiku: category regression
- sqlglot__w8667_8674__mini54: category fail_and_regression
- sqlglot__w9020_9024__mini54: category functional_fail
- sqlglot__w9020_9024__luna: category regression
- sqlglot__w9020_9024__haiku: resolved here but not by every model
- sqlglot__w7108_7115__luna: resolved here but not by every model
- sqlglot__w7108_7115__haiku: resolved here but not by every model
- sqlglot__w7108_7115__mini54: category functional_fail
- sqlglot__w8778_8788__haiku: resolved here but not by every model
- sqlglot__w8778_8788__mini54: category functional_fail
- sqlglot__w8778_8788__luna: category functional_fail
- sqlglot__w8874_8859__mini54: category functional_fail
- sqlglot__w8874_8859__luna: category fail_and_regression
- sqlglot__w8874_8859__haiku: resolved here but not by every model
- sqlglot__w6987_6991__luna: resolved here but not by every model
- sqlglot__w6987_6991__haiku: resolved here but not by every model
- sqlglot__w6987_6991__mini54: category fail_and_regression

## Measured

- Max overlapping shards: 14; max overlapping agents: 14
- First shard start 2026-11-16T03:45:40Z, last shard end 2026-11-16T04:14:20Z: 1720 s
- Shard time: sum 15226 s, longest 1718 s
- Preparation (sum over shards): environment 623.6 s, base images 408.8 s, task images 45.6 s, reference checks 374.7 s
- API cost estimate: runs $3.81372, pre-launch model checks $0.000241; sum of run budgets $22.12
- Shard time runs from the start of environment preparation to the shard's last step; runner queueing, checkout and the plan/precheck/aggregate jobs are not included. Overlap is computed from recorded start/end times.

## Shards

| tag | shard | n_tasks | n_slots_run | seconds | cpus | mem_gb | env_seconds | base_image_seconds | task_image_seconds | reference_check_seconds | base_builds | base_reuses | freeze_ok | disk_free_gb_end |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| d1 | 0 | 1 | 3 | 1169 | 4 | 15.6 | 49.2 | 30.6 | 4.2 | 28.4 | 1 | 0 | True | 88.8 |
| d1 | 1 | 1 | 3 | 1595 | 4 | 15.6 | 39.4 | 35.1 | 3.9 | 30.9 | 1 | 0 | True | 88.8 |
| d1 | 2 | 1 | 3 | 1016 | 4 | 15.6 | 50.4 | 32.0 | 4.3 | 28.7 | 1 | 0 | True | 88.8 |
| d1 | 3 | 1 | 3 | 1469 | 4 | 15.6 | 60.7 | 32.1 | 4.5 | 30.4 | 1 | 0 | True | 88.8 |
| d1 | 4 | 1 | 3 | 1112 | 4 | 15.3 | 39.6 | 23.1 | 2.0 | 16.1 | 1 | 0 | True | 92.3 |
| d1 | 5 | 1 | 3 | 1169 | 4 | 15.6 | 45.5 | 30.1 | 4.4 | 40.5 | 1 | 0 | True | 88.8 |
| d1 | 6 | 1 | 3 | 1718 | 4 | 15.6 | 45.7 | 38.7 | 4.0 | 21.1 | 1 | 0 | True | 88.8 |
| d1 | 7 | 1 | 3 | 1606 | 4 | 15.6 | 54.2 | 33.1 | 4.5 | 40.4 | 1 | 0 | True | 88.8 |
| d1 | 8 | 1 | 3 | 650 | 4 | 15.6 | 43.9 | 36.7 | 4.0 | 22.3 | 1 | 0 | True | 88.8 |
| d1 | 9 | 1 | 3 | 978 | 4 | 15.3 | 39.5 | 23.9 | 2.0 | 27.6 | 1 | 0 | True | 92.3 |
| d1 | 10 | 1 | 3 | 498 | 4 | 15.3 | 39.0 | 23.6 | 1.9 | 17.8 | 1 | 0 | True | 92.3 |
| d1 | 11 | 1 | 3 | 1047 | 4 | 15.3 | 39.3 | 24.6 | 2.0 | 26.0 | 1 | 0 | True | 92.3 |
| d1 | 12 | 1 | 3 | 774 | 4 | 15.3 | 39.6 | 22.9 | 2.0 | 27.5 | 1 | 0 | True | 92.3 |
| d1 | 13 | 1 | 3 | 423 | 4 | 15.3 | 37.6 | 22.3 | 1.9 | 17.0 | 1 | 0 | True | 92.3 |
