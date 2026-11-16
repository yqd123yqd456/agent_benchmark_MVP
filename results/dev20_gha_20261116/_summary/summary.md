# GitHub Actions round dev20_gha_20261116

Development-set retest under one protocol: 20 development tasks x Luna/Haiku/Sonnet = 60 runs. These tasks are development tasks and must be excluded from the final benchmark set.

Generated 2026-11-16T02:19:14Z; manifest `tasks/rounds/dev20_actions.json`; code ['554d6694fd81879bef1e699c8a5e3b2d7ce3c3af', 'f0bf121e8fc4a2055956ede2546d057ab945c770']; grader ['1.3'].

## Completeness (not the workflow colour)

- Expected: 20 tasks x 3 conditions = 60 combinations (60 unique in the assignment)
- With a record: 60; with a valid model score: **60**
- Budget stops: none
- Infrastructure failures: none
- Missing: none
- Needs rerun: none; duplicate valid results: none
- Complete: **yes**

## Per model

| condition | model | expected | valid_scores | resolved | model_failure | mean_score_over_valid | budget_exceeded | infra_error | missing | api_cost_usd_estimate | prompt_tokens | completion_tokens | agent_seconds | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 20 | 20 | 18 | 2 | 0.9 | 0 | 0 | 0 | 0.138882 | 4221752 | 99090 | 1892.3 | 630.0 |
| haiku | anthropic/claude-haiku-5-5 | 20 | 20 | 20 | 0 | 1.0 | 0 | 0 | 0 | 0.153903 | 3729527 | 143496 | 1440.2 | 647.4 |
| sonnet | anthropic/claude-sonnet-5-5 | 20 | 20 | 20 | 0 | 1.0 | 0 | 0 | 0 | 1.53037 | 1887881 | 64222 | 1315.9 | 663.0 |

Infrastructure errors, budget stops and missing runs are not model failures. Estimates from litellm's price table and the token usage reported by the providers, including per-run access checks and every attempt. Not a provider invoice.

## Per tier (resolved / valid scores)

tier = size of the reference change (easy/mid/hard) for the 15 round-3 tasks; 'early' = the 5 first development tasks (not tiered, prompts written with knowledge of the hidden tests). Tiers are a selection label, not a measured difficulty.

| tier | luna | haiku | sonnet |
|---|---|---|---|
| early | 5/5 | 5/5 | 5/5 |
| easy | 5/5 | 5/5 | 5/5 |
| hard | 4/5 | 5/5 | 5/5 |
| mid | 4/5 | 5/5 | 5/5 |

## Per task and model

| instance_id | tier | shard | condition | outcome | category | score | f2p | p2p_not_passed | exit_status | attempts | api_calls | cost_usd | prompt_tokens | completion_tokens | agent_seconds | model_query_seconds | tool_seconds | eval_seconds | tag | exit_reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sqlglot__pr6665 | early | 5 | luna | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 18 | 0.008686 | 287376 | 5916 | 129.6 | 98.06 | 31.28 | 23.4 | d1 | completed |
| sqlglot__pr6665 | early | 5 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 25 | 0.016583 | 518250 | 14513 | 168.9 | 73.95 | 94.78 | 23.3 | d1 | completed |
| sqlglot__pr6665 | early | 5 | sonnet | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 20 | 0.163805 | 325250 | 7005 | 100.8 | 67.64 | 33.03 | 23.7 | d1 | completed |
| sqlglot__pr6876 | hard | 0 | luna | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 15 | 0.007233 | 202237 | 5125 | 87.4 | 81.33 | 6.01 | 24.6 | d1 | completed |
| sqlglot__pr6876 | hard | 0 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 11 | 0.005922 | 99794 | 6719 | 43.3 | 34.43 | 8.81 | 24.1 | d1 | completed |
| sqlglot__pr6876 | hard | 0 | sonnet | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 12 | 0.10346 | 133159 | 4933 | 54.4 | 42.2 | 12.17 | 24.1 | d1 | completed |
| sqlglot__pr7263 | hard | 4 | luna | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 13 | 0.006141 | 164532 | 4637 | 77.0 | 68.58 | 8.34 | 23.3 | d1 | completed |
| sqlglot__pr7263 | hard | 4 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 8 | 0.006472 | 101305 | 6202 | 34.6 | 26.74 | 7.81 | 23.5 | d1 | completed |
| sqlglot__pr7263 | hard | 4 | sonnet | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 7 | 0.061967 | 66550 | 2261 | 24.7 | 18.83 | 5.8 | 25.1 | d1 | completed |
| sqlglot__pr7631 | early | 6 | luna | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 11 | 0.003883 | 83619 | 3302 | 58.3 | 53.67 | 4.6 | 27.5 | d1 | completed |
| sqlglot__pr7631 | early | 6 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 6 | 0.002957 | 33057 | 3004 | 18.5 | 15.65 | 2.78 | 26.9 | d1 | completed |
| sqlglot__pr7631 | early | 6 | sonnet | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 5 | 0.035426 | 22950 | 1493 | 16.6 | 13.79 | 2.78 | 28.0 | d1 | completed |
| sqlglot__pr7649 | hard | 1 | luna | model_failure | functional_fail | 0.0 | 0/1 | 0 | Submitted | 1 | 20 | 0.009889 | 314625 | 7808 | 131.6 | 121.25 | 10.23 | 23.3 | d1 | completed |
| sqlglot__pr7649 | hard | 1 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 17 | 0.017025 | 357462 | 18492 | 110.9 | 82.06 | 28.76 | 22.2 | d1 | completed |
| sqlglot__pr7649 | hard | 1 | sonnet | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 15 | 0.165485 | 204852 | 8604 | 98.1 | 70.36 | 27.71 | 23.3 | d1 | completed |
| sqlglot__pr8007 | early | 7 | luna | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 23 | 0.011647 | 472318 | 6330 | 156.8 | 113.57 | 42.82 | 33.9 | d1 | completed |
| sqlglot__pr8007 | early | 7 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 18 | 0.013962 | 358399 | 13492 | 173.8 | 62.49 | 111.17 | 33.9 | d1 | completed |
| sqlglot__pr8007 | early | 7 | sonnet | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 14 | 0.146173 | 224120 | 6337 | 209.8 | 51.5 | 158.24 | 34.0 | d1 | completed |
| sqlglot__pr8044 | hard | 2 | luna | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 20 | 0.011922 | 348348 | 10285 | 159.7 | 143.48 | 16.04 | 36.9 | d1 | completed |
| sqlglot__pr8044 | hard | 2 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 20 | 0.017993 | 515795 | 16714 | 100.0 | 89.44 | 10.41 | 34.7 | d1 | completed |
| sqlglot__pr8044 | hard | 2 | sonnet | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 13 | 0.122192 | 193144 | 4916 | 43.1 | 35.64 | 7.38 | 38.5 | d1 | completed |
| sqlglot__pr8260 | easy | 0 | luna | resolved | resolved | 1.0 | 2/2 | 0 | Submitted | 1 | 13 | 0.005328 | 149227 | 3354 | 64.6 | 55.24 | 9.23 | 22.0 | d1 | completed |
| sqlglot__pr8260 | easy | 0 | haiku | resolved | resolved | 1.0 | 2/2 | 0 | Submitted | 1 | 10 | 0.003322 | 72573 | 2627 | 23.3 | 16.49 | 6.76 | 21.9 | d1 | completed |
| sqlglot__pr8260 | easy | 0 | sonnet | resolved | resolved | 1.0 | 2/2 | 0 | Submitted | 1 | 8 | 0.044491 | 51861 | 1708 | 22.6 | 18.69 | 3.89 | 22.6 | d1 | completed |
| sqlglot__pr8284 | mid | 5 | luna | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 16 | 0.008882 | 281852 | 5583 | 94.7 | 87.1 | 7.53 | 22.5 | d1 | completed |
| sqlglot__pr8284 | mid | 5 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 11 | 0.004511 | 90271 | 4318 | 50.9 | 26.31 | 24.57 | 22.6 | d1 | completed |
| sqlglot__pr8284 | mid | 5 | sonnet | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 9 | 0.07674 | 92807 | 2933 | 53.2 | 28.43 | 24.69 | 22.5 | d1 | completed |
| sqlglot__pr8369 | mid | 4 | luna | resolved | resolved | 1.0 | 2/2 | 0 | Submitted | 1 | 20 | 0.009772 | 370592 | 4934 | 99.4 | 91.0 | 8.28 | 23.3 | d1 | completed |
| sqlglot__pr8369 | mid | 4 | haiku | resolved | resolved | 1.0 | 2/2 | 0 | Submitted | 1 | 9 | 0.004412 | 80139 | 3960 | 26.5 | 21.73 | 4.75 | 23.4 | d1 | completed |
| sqlglot__pr8369 | mid | 4 | sonnet | resolved | resolved | 1.0 | 2/2 | 0 | Submitted | 1 | 7 | 0.054498 | 51896 | 2078 | 50.6 | 19.64 | 30.92 | 23.3 | d1 | completed |
| sqlglot__pr8389 | early | 6 | luna | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 21 | 0.010293 | 304592 | 9469 | 168.9 | 130.64 | 38.19 | 23.9 | d2 | completed |
| sqlglot__pr8389 | early | 6 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 29 | 0.019205 | 616445 | 17903 | 257.7 | 93.78 | 163.67 | 29.4 | d1 | completed |
| sqlglot__pr8389 | early | 6 | sonnet | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 12 | 0.10855 | 143730 | 5150 | 240.7 | 46.24 | 194.37 | 28.3 | d1 | completed |
| sqlglot__pr8596 | hard | 3 | luna | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 12 | 0.007842 | 196312 | 5548 | 84.1 | 78.63 | 5.42 | 30.2 | d1 | completed |
| sqlglot__pr8596 | hard | 3 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 13 | 0.008508 | 201047 | 7458 | 67.3 | 35.29 | 32.0 | 31.2 | d1 | completed |
| sqlglot__pr8596 | hard | 3 | sonnet | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 7 | 0.093631 | 82897 | 4109 | 57.5 | 32.73 | 24.69 | 30.7 | d1 | completed |
| sqlglot__pr8632 | mid | 2 | luna | resolved | resolved | 1.0 | 2/2 | 0 | Submitted | 1 | 14 | 0.006147 | 177089 | 4138 | 78.6 | 67.79 | 10.7 | 45.5 | d1 | completed |
| sqlglot__pr8632 | mid | 2 | haiku | resolved | resolved | 1.0 | 2/2 | 0 | Submitted | 1 | 7 | 0.004254 | 66766 | 3734 | 63.3 | 19.08 | 44.21 | 45.4 | d1 | completed |
| sqlglot__pr8632 | mid | 2 | sonnet | resolved | resolved | 1.0 | 2/2 | 0 | Submitted | 1 | 7 | 0.0638 | 64969 | 2306 | 34.1 | 20.14 | 13.91 | 50.5 | d1 | completed |
| sqlglot__pr8762 | easy | 3 | luna | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 19 | 0.006925 | 234056 | 4767 | 85.8 | 77.45 | 8.17 | 33.4 | d1 | completed |
| sqlglot__pr8762 | easy | 3 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 9 | 0.003947 | 72990 | 3319 | 22.2 | 16.0 | 6.21 | 31.1 | d1 | completed |
| sqlglot__pr8762 | easy | 3 | sonnet | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 5 | 0.052639 | 44267 | 1588 | 17.5 | 14.31 | 3.14 | 31.0 | d1 | completed |
| sqlglot__pr8769 | easy | 1 | luna | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 12 | 0.002999 | 66857 | 2725 | 84.5 | 44.69 | 39.76 | 31.8 | d1 | completed |
| sqlglot__pr8769 | easy | 1 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 6 | 0.001937 | 27796 | 1668 | 35.6 | 8.66 | 26.94 | 30.9 | d1 | completed |
| sqlglot__pr8769 | easy | 1 | sonnet | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 3 | 0.028038 | 15251 | 932 | 36.4 | 8.22 | 28.21 | 32.1 | d1 | completed |
| sqlglot__pr8825 | easy | 0 | luna | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 9 | 0.002587 | 55462 | 1896 | 44.3 | 37.39 | 6.82 | 36.1 | d1 | completed |
| sqlglot__pr8825 | easy | 0 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 6 | 0.00252 | 37127 | 2047 | 15.8 | 11.04 | 4.75 | 36.5 | d1 | completed |
| sqlglot__pr8825 | easy | 0 | sonnet | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 5 | 0.037204 | 29167 | 1329 | 17.4 | 12.54 | 4.84 | 37.4 | d1 | completed |
| sqlglot__pr8905 | mid | 7 | luna | model_failure | functional_fail | 0.0 | 0/1 | 0 | Submitted | 1 | 9 | 0.003435 | 70124 | 2908 | 47.7 | 41.62 | 5.98 | 36.4 | d2 | completed |
| sqlglot__pr8905 | mid | 7 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 11 | 0.005174 | 100088 | 4931 | 35.6 | 24.1 | 11.44 | 54.1 | d1 | completed |
| sqlglot__pr8905 | mid | 7 | sonnet | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 8 | 0.060341 | 53742 | 2401 | 38.3 | 22.25 | 16.03 | 54.2 | d1 | completed |
| sqlglot__pr8952 | mid | 3 | luna | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 12 | 0.003807 | 88876 | 3170 | 59.3 | 53.32 | 5.95 | 37.6 | d1 | completed |
| sqlglot__pr8952 | mid | 3 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 7 | 0.002554 | 44836 | 2145 | 16.5 | 12.34 | 4.18 | 36.4 | d1 | completed |
| sqlglot__pr8952 | mid | 3 | sonnet | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 5 | 0.031237 | 25721 | 1055 | 23.5 | 11.18 | 12.29 | 37.3 | d1 | completed |
| sqlglot__pr8994 | easy | 2 | luna | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 16 | 0.005783 | 197894 | 3400 | 112.3 | 62.11 | 50.06 | 55.3 | d1 | completed |
| sqlglot__pr8994 | easy | 2 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 9 | 0.004023 | 97686 | 2593 | 130.0 | 15.66 | 114.29 | 55.8 | d1 | completed |
| sqlglot__pr8994 | easy | 2 | sonnet | resolved | resolved | 1.0 | 1/1 | 0 | Submitted | 1 | 6 | 0.046952 | 42721 | 1673 | 139.4 | 20.17 | 119.23 | 56.1 | d1 | completed |
| sqlglot__pr9088 | early | 1 | luna | resolved | resolved | 1.0 | 2/2 | 0 | Submitted | 1 | 13 | 0.005681 | 155764 | 3795 | 67.7 | 60.79 | 6.8 | 39.1 | d1 | completed |
| sqlglot__pr9088 | early | 1 | haiku | resolved | resolved | 1.0 | 2/2 | 0 | Submitted | 1 | 19 | 0.008622 | 237701 | 7657 | 45.5 | 38.41 | 7.04 | 40.1 | d1 | completed |
| sqlglot__pr9088 | early | 1 | sonnet | resolved | resolved | 1.0 | 2/2 | 0 | Submitted | 1 | 4 | 0.033741 | 18827 | 1411 | 37.2 | 11.93 | 25.3 | 40.3 | d1 | completed |

## Tasks on which the models differ

- sqlglot__pr7649: {'luna': 'functional_fail', 'haiku': 'resolved', 'sonnet': 'resolved'}
- sqlglot__pr8905: {'luna': 'functional_fail', 'haiku': 'resolved', 'sonnet': 'resolved'}

## Patches to review by hand

- sqlglot__pr7649__haiku: resolved here but not by every model
- sqlglot__pr7649__sonnet: resolved here but not by every model
- sqlglot__pr7649__luna: category functional_fail
- sqlglot__pr8905__sonnet: resolved here but not by every model
- sqlglot__pr8905__luna: category functional_fail
- sqlglot__pr8905__haiku: resolved here but not by every model

## Measured

- Max overlapping shards: 8; max overlapping agents: 7
- First shard start 2026-11-16T01:39:31Z, last shard end 2026-11-16T02:17:20Z: 2269 s
- Shard time: sum 9874 s, longest 1735 s
- Preparation (sum over shards): environment 435.5 s, base images 351.4 s, task images 57.8 s, reference checks 709.8 s
- API cost estimate: runs $1.823155, pre-launch model checks $0.002851; sum of run budgets $12.0
- Shard time runs from the start of environment preparation to the shard's last step; runner queueing, checkout and the plan/precheck/aggregate jobs are not included. Overlap is computed from recorded start/end times.

## Shards

| tag | shard | n_tasks | n_slots_run | seconds | cpus | mem_gb | env_seconds | base_image_seconds | task_image_seconds | reference_check_seconds | base_builds | base_reuses | freeze_ok | disk_free_gb_end |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| d1 | 0 | 3 | 9 | 973 | 4 | 15.3 | 40.8 | 34.7 | 5.7 | 82.6 | 2 | 1 | True | 92.1 |
| d1 | 1 | 3 | 9 | 1305 | 4 | 15.3 | 42.9 | 44.1 | 5.9 | 94.2 | 2 | 1 | True | 92.1 |
| d1 | 2 | 3 | 9 | 1735 | 4 | 15.6 | 54.9 | 48.5 | 12.7 | 138.4 | 2 | 1 | True | 88.7 |
| d1 | 3 | 3 | 9 | 1115 | 4 | 15.3 | 37.9 | 35.0 | 5.9 | 98.1 | 2 | 1 | True | 92.1 |
| d1 | 4 | 2 | 6 | 686 | 4 | 15.3 | 36.3 | 23.5 | 3.8 | 46.8 | 1 | 1 | True | 92.4 |
| d1 | 5 | 2 | 6 | 990 | 4 | 15.3 | 40.1 | 23.9 | 3.7 | 45.6 | 1 | 1 | True | 92.4 |
| d1 | 6 | 2 | 6 | 1241 | 4 | 15.6 | 42.0 | 37.7 | 7.9 | 55.4 | 1 | 1 | True | 89.0 |
| d1 | 7 | 2 | 6 | 1304 | 4 | 15.6 | 62.3 | 54.6 | 8.4 | 88.0 | 2 | 0 | True | 88.7 |
| d2 | 6 | 2 | 1 | 311 | 4 | 15.3 | 39.6 | 24.2 | 1.9 | 23.9 | 1 | 0 | True | 92.5 |
| d2 | 7 | 2 | 1 | 213 | 4 | 15.3 | 38.7 | 25.2 | 1.9 | 36.8 | 1 | 0 | True | 92.4 |
