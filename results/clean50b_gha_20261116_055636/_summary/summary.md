# GitHub Actions round clean50b_gha_20261116_055636

clean50 batch B: 20 single-PR development tasks x Luna / Haiku / GPT-5.4 mini = 60 runs. Development tasks, not a held-out benchmark. One run per model and task.

Generated 2026-12-29T00:38:12Z; manifest `tasks/rounds/clean50_b_actions.json`; code ['ba731a4481f80b4bf030002fbd5a82ecf2584671']; grader ['1.4'].

## Completeness (not the workflow colour)

- Expected: 20 tasks x 3 conditions = 60 combinations (60 unique in the assignment)
- With a record: 60; with a valid model score: **60**
- Budget stops: none
- Infrastructure failures: none
- Missing: none
- Needs rerun: none; duplicate valid results: none
- Complete: **yes**

## Per model

| condition | model | expected | valid_scores | resolved | model_failure | mean_score_over_valid | budget_exceeded | infra_error | missing | ended_by_step_or_time_limit | exit_statuses | api_retry_log_lines | api_cost_usd_estimate | prompt_tokens | completion_tokens | agent_seconds | eval_seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| luna | openai/gpt-6-luna | 20 | 20 | 19 | 1 | 0.95 | 0 | 0 | 0 | 0 | {'Submitted': 20} | 0 | 0.136579 | 3941945 | 105346 | 2136.5 | 556.6 |
| haiku | anthropic/claude-haiku-5-5 | 20 | 20 | 20 | 0 | 1.0 | 0 | 0 | 0 | 0 | {'Submitted': 20} | 0 | 0.14099 | 3308476 | 131852 | 1775.0 | 550.4 |
| mini54 | openai/gpt-5.4-mini | 20 | 20 | 9 | 11 | 0.45 | 0 | 0 | 0 | 0 | {'RepeatedFormatError': 2, 'Submitted': 18} | 0 | 0.815575 | 3296599 | 73272 | 874.8 | 516.0 |

Infrastructure errors, budget stops and missing runs are not model failures. Estimates from litellm's price table and the token usage reported by the providers, including per-run access checks and every attempt. Not a provider invoice.

## Per tier (resolved / valid scores)

No size tier is recorded in the task files of this batch; see tasks/rounds/clean50_b_selection.md.

| tier | luna | haiku | mini54 |
|---|---|---|---|
| - | 19/20 | 20/20 | 9/20 |

## Per task and model

| instance_id | n_prs | tier | shard | condition | outcome | category | score | f2p | p2p_not_passed | unexpected_failures | exit_status | attempts | api_calls | cost_usd | prompt_tokens | completion_tokens | agent_seconds | model_query_seconds | tool_seconds | eval_seconds | tag | exit_reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sqlglot__pr7278 |  | - | 0 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 10 | 0.003756 | 85516 | 2874 | 62.9 | 38.83 | 23.97 | 26.2 | d1 | completed |
| sqlglot__pr7278 |  | - | 0 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 12 | 0.006257 | 143447 | 5650 | 58.2 | 30.8 | 27.35 | 24.3 | d1 | completed |
| sqlglot__pr7278 |  | - | 0 | mini54 | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 8 | 0.018823 | 48912 | 1910 | 26.0 | 17.96 | 7.95 | 25.6 | d1 | completed |
| sqlglot__pr7281 |  | - | 4 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 15 | 0.007674 | 193403 | 7030 | 113.1 | 87.26 | 25.64 | 22.6 | d1 | completed |
| sqlglot__pr7281 |  | - | 4 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 12 | 0.009783 | 208659 | 9650 | 131.8 | 46.76 | 84.98 | 24.0 | d1 | completed |
| sqlglot__pr7281 |  | - | 4 | mini54 | model_failure | regression | 0.0 | 1/1 | 4 | 0 | Submitted | 1 | 18 | 0.073926 | 327879 | 6771 | 60.6 | 53.23 | 7.14 | 23.1 | d1 | completed |
| sqlglot__pr7405 |  | - | 1 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 13 | 0.005078 | 146097 | 3652 | 93.1 | 52.49 | 40.55 | 23.0 | d1 | completed |
| sqlglot__pr7405 |  | - | 1 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 8 | 0.003906 | 68617 | 3607 | 40.6 | 16.72 | 23.8 | 22.2 | d1 | completed |
| sqlglot__pr7405 |  | - | 1 | mini54 | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 6 | 0.012424 | 28310 | 1176 | 17.0 | 11.99 | 4.94 | 23.4 | d1 | completed |
| sqlglot__pr7656 |  | - | 5 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 28 | 0.018109 | 739235 | 11489 | 168.8 | 149.24 | 19.01 | 26.8 | d1 | completed |
| sqlglot__pr7656 |  | - | 5 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 17 | 0.012685 | 321068 | 11743 | 97.0 | 55.23 | 41.7 | 26.3 | d1 | completed |
| sqlglot__pr7656 |  | - | 5 | mini54 | model_failure | functional_fail | 0.0 | 0/1 | 0 | 0 | Submitted | 1 | 20 | 0.077994 | 362106 | 6924 | 67.2 | 56.57 | 9.85 | 27.3 | d1 | completed |
| sqlglot__pr7665 |  | - | 12 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 11 | 0.006623 | 145588 | 6009 | 83.0 | 74.97 | 7.94 | 36.6 | d1 | completed |
| sqlglot__pr7665 |  | - | 12 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 4 | 0.002187 | 25629 | 1753 | 12.5 | 9.17 | 3.35 | 36.5 | d1 | completed |
| sqlglot__pr7665 |  | - | 12 | mini54 | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 7 | 0.012298 | 28792 | 1279 | 20.7 | 16.63 | 4.03 | 36.1 | d1 | completed |
| sqlglot__pr7686 |  | - | 6 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 12 | 0.003686 | 81168 | 3459 | 73.9 | 49.39 | 24.42 | 22.9 | d1 | completed |
| sqlglot__pr7686 |  | - | 6 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 8 | 0.003556 | 62531 | 3290 | 40.6 | 17.98 | 22.62 | 22.2 | d1 | completed |
| sqlglot__pr7686 |  | - | 6 | mini54 | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 7 | 0.019189 | 53190 | 1528 | 16.9 | 14.82 | 2.07 | 21.5 | d1 | completed |
| sqlglot__pr7718 |  | - | 2 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 13 | 0.006892 | 210014 | 4267 | 95.7 | 54.45 | 41.07 | 22.5 | d1 | completed |
| sqlglot__pr7718 |  | - | 2 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 7 | 0.003223 | 54737 | 2728 | 56.7 | 15.41 | 41.21 | 22.5 | d1 | completed |
| sqlglot__pr7718 |  | - | 2 | mini54 | model_failure | fail_and_regression | 0.0 | 0/1 | 2 | 0 | Submitted | 1 | 22 | 0.0672 | 390272 | 4439 | 52.4 | 44.43 | 7.85 | 22.3 | d1 | completed |
| sqlglot__pr7737 |  | - | 13 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 18 | 0.008184 | 273058 | 5370 | 117.2 | 68.84 | 48.27 | 21.3 | d1 | completed |
| sqlglot__pr7737 |  | - | 13 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 8 | 0.004066 | 66632 | 3870 | 81.3 | 20.44 | 60.86 | 21.1 | d1 | completed |
| sqlglot__pr7737 |  | - | 13 | mini54 | model_failure | empty_patch | 0.0 | 0/1 |  | 0 | RepeatedFormatError | 1 | 25 | 0.095883 | 471380 | 7951 | 86.9 | 68.61 | 18.19 |  | d1 | completed |
| sqlglot__pr7791 |  | - | 3 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 13 | 0.005949 | 125771 | 5981 | 108.8 | 74.13 | 34.55 | 21.2 | d1 | completed |
| sqlglot__pr7791 |  | - | 3 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 10 | 0.004097 | 82606 | 3484 | 58.1 | 23.76 | 34.3 | 21.7 | d1 | completed |
| sqlglot__pr7791 |  | - | 3 | mini54 | model_failure | empty_patch | 0.0 | 0/1 |  | 0 | RepeatedFormatError | 1 | 18 | 0.052272 | 192598 | 5709 | 53.4 | 47.08 | 6.12 |  | d1 | completed |
| sqlglot__pr7955 |  | - | 15 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 11 | 0.00415 | 84385 | 3791 | 116.3 | 48.93 | 67.27 | 36.6 | d1 | completed |
| sqlglot__pr7955 |  | - | 15 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 7 | 0.002961 | 39146 | 3022 | 83.0 | 18.57 | 64.37 | 36.1 | d1 | completed |
| sqlglot__pr7955 |  | - | 15 | mini54 | model_failure | functional_fail | 0.0 | 0/1 | 0 | 0 | Submitted | 1 | 9 | 0.026185 | 79129 | 2465 | 30.5 | 22.47 | 7.95 | 36.0 | d1 | completed |
| sqlglot__pr8025 |  | - | 7 | luna | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 13 | 0.005811 | 124240 | 5793 | 90.3 | 67.8 | 22.45 | 21.1 | d1 | completed |
| sqlglot__pr8025 |  | - | 7 | haiku | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 5 | 0.003731 | 44013 | 3674 | 76.2 | 18.45 | 57.73 | 21.7 | d1 | completed |
| sqlglot__pr8025 |  | - | 7 | mini54 | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 9 | 0.028452 | 60418 | 3668 | 31.2 | 27.21 | 3.98 | 20.9 | d1 | completed |
| sqlglot__pr8144 |  | - | 16 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 11 | 0.003172 | 79041 | 2165 | 77.7 | 32.83 | 44.79 | 22.1 | d1 | completed |
| sqlglot__pr8144 |  | - | 16 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 10 | 0.003738 | 74413 | 3078 | 62.4 | 18.43 | 43.89 | 22.0 | d1 | completed |
| sqlglot__pr8144 |  | - | 16 | mini54 | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 9 | 0.022197 | 59704 | 2186 | 27.0 | 20.91 | 6.07 | 21.9 | d1 | completed |
| sqlglot__pr8158 |  | - | 17 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 12 | 0.004514 | 124005 | 3099 | 110.0 | 44.34 | 65.53 | 32.2 | d1 | completed |
| sqlglot__pr8158 |  | - | 17 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 14 | 0.006945 | 158253 | 6366 | 101.8 | 36.83 | 64.91 | 33.6 | d1 | completed |
| sqlglot__pr8158 |  | - | 17 | mini54 | model_failure | functional_fail | 0.0 | 0/1 | 0 | 0 | Submitted | 1 | 13 | 0.041949 | 140832 | 4113 | 42.0 | 33.05 | 8.87 | 33.0 | d1 | completed |
| sqlglot__pr8219 |  | - | 18 | luna | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 16 | 0.00875 | 274483 | 5726 | 147.4 | 71.85 | 75.41 | 21.7 | d1 | completed |
| sqlglot__pr8219 |  | - | 18 | haiku | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 14 | 0.013564 | 286521 | 14274 | 148.5 | 70.04 | 78.42 | 21.6 | d1 | completed |
| sqlglot__pr8219 |  | - | 18 | mini54 | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 12 | 0.040248 | 152496 | 3404 | 68.2 | 28.83 | 39.13 | 22.0 | d1 | completed |
| sqlglot__pr8221 |  | - | 19 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 15 | 0.008427 | 246822 | 5915 | 128.5 | 72.87 | 55.49 | 28.9 | d1 | completed |
| sqlglot__pr8221 |  | - | 19 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 29 | 0.019759 | 626761 | 17931 | 155.4 | 91.58 | 63.63 | 29.9 | d1 | completed |
| sqlglot__pr8221 |  | - | 19 | mini54 | model_failure | functional_fail | 0.0 | 0/1 | 0 | 0 | Submitted | 1 | 23 | 0.070401 | 351342 | 5898 | 80.0 | 58.33 | 21.49 | 29.1 | d1 | completed |
| sqlglot__pr8247 |  | - | 8 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 13 | 0.004267 | 108349 | 3465 | 73.2 | 50.51 | 22.45 | 21.6 | d1 | completed |
| sqlglot__pr8247 |  | - | 8 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 8 | 0.003263 | 58764 | 2988 | 37.2 | 16.02 | 21.18 | 21.7 | d1 | completed |
| sqlglot__pr8247 |  | - | 8 | mini54 | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 10 | 0.023115 | 81362 | 1929 | 22.7 | 18.58 | 4.03 | 21.9 | d1 | completed |
| sqlglot__pr8324 |  | - | 9 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 16 | 0.00822 | 214164 | 7109 | 114.9 | 88.88 | 25.96 | 24.0 | d1 | completed |
| sqlglot__pr8324 |  | - | 9 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 10 | 0.00659 | 110573 | 6864 | 101.9 | 33.92 | 67.91 | 23.0 | d1 | completed |
| sqlglot__pr8324 |  | - | 9 | mini54 | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 9 | 0.027156 | 68876 | 2892 | 33.5 | 24.49 | 8.94 | 23.1 | d1 | completed |
| sqlglot__pr8467 |  | - | 10 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 14 | 0.007944 | 220212 | 6131 | 98.8 | 71.88 | 26.86 | 26.9 | d1 | completed |
| sqlglot__pr8467 |  | - | 10 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 10 | 0.005639 | 91763 | 6104 | 108.6 | 31.53 | 77.05 | 26.0 | d1 | completed |
| sqlglot__pr8467 |  | - | 10 | mini54 | model_failure | functional_fail | 0.0 | 0/1 | 0 | 0 | Submitted | 1 | 15 | 0.044261 | 192151 | 3696 | 46.4 | 36.8 | 9.54 | 25.7 | d1 | completed |
| sqlglot__pr8879 |  | - | 14 | luna | resolved | resolved | 1.0 | 4/4 | 0 | 0 | Submitted | 1 | 13 | 0.004202 | 97419 | 3854 | 59.5 | 49.73 | 9.68 | 36.4 | d1 | completed |
| sqlglot__pr8879 |  | - | 14 | haiku | resolved | resolved | 1.0 | 4/4 | 0 | 0 | Submitted | 1 | 9 | 0.002853 | 58717 | 2438 | 46.8 | 15.79 | 30.96 | 36.0 | d1 | completed |
| sqlglot__pr8879 |  | - | 14 | mini54 | model_failure | fail_and_regression | 0.0 | 2/4 | 15 | 0 | Submitted | 1 | 10 | 0.022044 | 76148 | 1888 | 26.0 | 20.27 | 5.64 | 39.7 | d1 | completed |
| sqlglot__pr9043 |  | - | 11 | luna | model_failure | functional_fail | 0.0 | 0/3 | 0 | 0 | Submitted | 1 | 19 | 0.011171 | 368975 | 8167 | 203.4 | 102.09 | 100.91 | 62.0 | d1 | completed |
| sqlglot__pr9043 |  | - | 11 | haiku | resolved | resolved | 1.0 | 3/3 | 0 | 0 | Submitted | 1 | 25 | 0.022187 | 725626 | 19338 | 276.4 | 93.23 | 183.0 | 58.0 | d1 | completed |
| sqlglot__pr9043 |  | - | 11 | mini54 | model_failure | functional_fail | 0.0 | 0/3 | 0 | 0 | Submitted | 1 | 10 | 0.039558 | 130702 | 3446 | 66.2 | 27.18 | 38.95 | 63.4 | d1 | completed |

## Tasks on which the models differ

- sqlglot__pr7718: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'fail_and_regression'}
- sqlglot__pr7791: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'empty_patch'}
- sqlglot__pr7281: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'regression'}
- sqlglot__pr7656: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'functional_fail'}
- sqlglot__pr8467: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'functional_fail'}
- sqlglot__pr9043: {'luna': 'functional_fail', 'haiku': 'resolved', 'mini54': 'functional_fail'}
- sqlglot__pr7737: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'empty_patch'}
- sqlglot__pr8879: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'fail_and_regression'}
- sqlglot__pr7955: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'functional_fail'}
- sqlglot__pr8158: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'functional_fail'}
- sqlglot__pr8221: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'functional_fail'}

## Patches to review by hand

- sqlglot__pr7718__mini54: category fail_and_regression
- sqlglot__pr7718__luna: resolved here but not by every model
- sqlglot__pr7718__haiku: resolved here but not by every model
- sqlglot__pr7791__luna: resolved here but not by every model
- sqlglot__pr7791__haiku: resolved here but not by every model
- sqlglot__pr7791__mini54: category empty_patch; exit status RepeatedFormatError
- sqlglot__pr7281__haiku: resolved here but not by every model
- sqlglot__pr7281__mini54: category regression
- sqlglot__pr7281__luna: resolved here but not by every model
- sqlglot__pr7656__mini54: category functional_fail
- sqlglot__pr7656__luna: resolved here but not by every model
- sqlglot__pr7656__haiku: resolved here but not by every model
- sqlglot__pr8467__haiku: resolved here but not by every model
- sqlglot__pr8467__mini54: category functional_fail
- sqlglot__pr8467__luna: resolved here but not by every model
- sqlglot__pr9043__mini54: category functional_fail
- sqlglot__pr9043__luna: category functional_fail
- sqlglot__pr9043__haiku: resolved here but not by every model
- sqlglot__pr7737__haiku: resolved here but not by every model
- sqlglot__pr7737__mini54: category empty_patch; exit status RepeatedFormatError
- sqlglot__pr7737__luna: resolved here but not by every model
- sqlglot__pr8879__mini54: category fail_and_regression
- sqlglot__pr8879__luna: resolved here but not by every model
- sqlglot__pr8879__haiku: resolved here but not by every model
- sqlglot__pr7955__luna: resolved here but not by every model
- sqlglot__pr7955__haiku: resolved here but not by every model
- sqlglot__pr7955__mini54: category functional_fail
- sqlglot__pr8158__mini54: category functional_fail
- sqlglot__pr8158__luna: resolved here but not by every model
- sqlglot__pr8158__haiku: resolved here but not by every model
- sqlglot__pr8221__haiku: resolved here but not by every model
- sqlglot__pr8221__mini54: category functional_fail
- sqlglot__pr8221__luna: resolved here but not by every model

## Measured

- Max overlapping shards: 20; max overlapping agents: 17
- First shard start 2026-11-16T05:58:06Z, last shard end 2026-11-16T06:14:16Z: 971 s
- Shard time: sum 9763 s, longest 969 s
- Preparation (sum over shards): environment 822.2 s, base images 552.9 s, task images 58.8 s, reference checks 558.6 s
- API cost estimate: runs $1.093144, pre-launch model checks $0.000241; sum of run budgets $21.0
- Shard time runs from the start of environment preparation to the shard's last step; runner queueing, checkout and the plan/precheck/aggregate jobs are not included. Overlap is computed from recorded start/end times.

## Shards

| tag | shard | n_tasks | n_slots_run | seconds | cpus | mem_gb | env_seconds | base_image_seconds | task_image_seconds | reference_check_seconds | base_builds | base_reuses | freeze_ok | disk_free_gb_end |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| d1 | 0 | 1 | 3 | 373 | 4 | 15.3 | 41.3 | 23.0 | 1.9 | 24.3 | 1 | 0 | True | 92.1 |
| d1 | 1 | 1 | 3 | 376 | 4 | 15.6 | 36.0 | 30.7 | 3.2 | 22.0 | 1 | 0 | True | 88.6 |
| d1 | 2 | 1 | 3 | 419 | 4 | 15.3 | 37.6 | 23.1 | 1.9 | 22.3 | 1 | 0 | True | 92.1 |
| d1 | 3 | 1 | 3 | 432 | 4 | 15.6 | 35.7 | 27.6 | 3.2 | 21.1 | 1 | 0 | True | 88.6 |
| d1 | 4 | 1 | 3 | 525 | 4 | 15.3 | 36.4 | 21.8 | 1.9 | 23.4 | 1 | 0 | True | 92.1 |
| d1 | 5 | 1 | 3 | 597 | 4 | 15.6 | 43.7 | 35.1 | 3.8 | 26.5 | 1 | 0 | True | 88.6 |
| d1 | 6 | 1 | 3 | 369 | 4 | 15.6 | 43.5 | 33.9 | 3.8 | 24.3 | 1 | 0 | True | 88.6 |
| d1 | 7 | 1 | 3 | 409 | 4 | 15.3 | 35.0 | 21.2 | 1.9 | 21.3 | 1 | 0 | True | 92.1 |
| d1 | 8 | 1 | 3 | 345 | 4 | 15.3 | 37.4 | 22.1 | 1.9 | 21.9 | 1 | 0 | True | 92.1 |
| d1 | 9 | 1 | 3 | 475 | 4 | 15.3 | 39.0 | 24.1 | 2.0 | 23.5 | 1 | 0 | True | 92.0 |
| d1 | 10 | 1 | 3 | 494 | 4 | 15.6 | 39.3 | 30.3 | 3.7 | 26.0 | 1 | 0 | True | 88.6 |
| d1 | 11 | 1 | 3 | 969 | 4 | 15.6 | 63.0 | 33.2 | 4.3 | 58.9 | 1 | 0 | True | 88.6 |
| d1 | 12 | 1 | 3 | 412 | 4 | 15.6 | 50.2 | 30.4 | 4.2 | 36.6 | 1 | 0 | True | 88.6 |
| d1 | 13 | 1 | 3 | 479 | 4 | 15.3 | 37.2 | 23.8 | 1.9 | 21.2 | 1 | 0 | True | 92.1 |
| d1 | 14 | 1 | 3 | 395 | 4 | 15.3 | 38.0 | 24.2 | 2.0 | 36.3 | 1 | 0 | True | 92.0 |
| d1 | 15 | 1 | 3 | 543 | 4 | 15.6 | 56.7 | 32.9 | 4.4 | 36.9 | 1 | 0 | True | 88.6 |
| d1 | 16 | 1 | 3 | 389 | 4 | 15.3 | 35.0 | 23.7 | 2.0 | 22.2 | 1 | 0 | True | 92.1 |
| d1 | 17 | 1 | 3 | 533 | 4 | 15.6 | 40.8 | 27.9 | 3.5 | 33.9 | 1 | 0 | True | 88.6 |
| d1 | 18 | 1 | 3 | 609 | 4 | 15.6 | 35.5 | 28.0 | 3.3 | 24.4 | 1 | 0 | True | 88.6 |
| d1 | 19 | 1 | 3 | 621 | 4 | 15.6 | 40.9 | 35.9 | 4.0 | 31.6 | 1 | 0 | True | 88.6 |
