# GitHub Actions round clean50a_gha_20261116_053527

clean50 batch A: 20 single-PR development tasks (8 easy + 12 mid by size of the reference change) x Luna / Haiku / GPT-5.4 mini = 60 runs. Development tasks, not a held-out benchmark. One run per model and task.

Generated 2026-11-16T05:57:32Z; manifest `tasks/rounds/clean50_a_actions.json`; code ['4044770bfc90904762ab84ae142e05eafda830c4']; grader ['1.4'].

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
| luna | openai/gpt-6-luna | 20 | 20 | 18 | 2 | 0.925 | 0 | 0 | 0 | 0 | {'Submitted': 20} | 1 | 0.135717 | 4135457 | 98467 | 1979.6 | 574.0 |
| haiku | anthropic/claude-haiku-5-5 | 20 | 20 | 20 | 0 | 1.0 | 0 | 0 | 0 | 0 | {'Submitted': 20} | 0 | 0.14727 | 3268438 | 142429 | 1244.5 | 570.4 |
| mini54 | openai/gpt-5.4-mini | 20 | 20 | 9 | 11 | 0.475 | 0 | 0 | 0 | 1 | {'LimitsExceeded': 1, 'RepeatedFormatError': 4, 'Submitted': 15} | 3 | 1.151213 | 5050464 | 79804 | 1553.8 | 432.5 |

Infrastructure errors, budget stops and missing runs are not model failures. Estimates from litellm's price table and the token usage reported by the providers, including per-run access checks and every attempt. Not a provider invoice.

## Per tier (resolved / valid scores)

easy / mid describe the size of the reference change (tasks/rounds/clean50_a_selection.md), not measured difficulty.

| tier | luna | haiku | mini54 |
|---|---|---|---|
| easy | 7/8 | 8/8 | 5/8 |
| mid | 11/12 | 12/12 | 4/12 |

## Per task and model

| instance_id | n_prs | tier | shard | condition | outcome | category | score | f2p | p2p_not_passed | unexpected_failures | exit_status | attempts | api_calls | cost_usd | prompt_tokens | completion_tokens | agent_seconds | model_query_seconds | tool_seconds | eval_seconds | tag | exit_reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sqlglot__pr6884 |  | easy | 10 | luna | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 13 | 0.005287 | 172446 | 3081 | 47.1 | 38.9 | 8.07 | 32.1 | d1 | completed |
| sqlglot__pr6884 |  | easy | 10 | haiku | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 9 | 0.003648 | 72852 | 3214 | 21.6 | 17.41 | 4.11 | 31.5 | d1 | completed |
| sqlglot__pr6884 |  | easy | 10 | mini54 | model_failure | empty_patch | 0.0 | 0/2 |  | 0 | RepeatedFormatError | 1 | 14 | 0.036081 | 118496 | 2999 | 43.9 | 35.84 | 7.73 |  | d1 | completed |
| sqlglot__pr6928 |  | easy | 11 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 9 | 0.002109 | 47776 | 1801 | 27.0 | 22.65 | 4.33 | 30.9 | d1 | completed |
| sqlglot__pr6928 |  | easy | 11 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 7 | 0.002255 | 40754 | 1882 | 13.4 | 10.77 | 2.64 | 30.7 | d1 | completed |
| sqlglot__pr6928 |  | easy | 11 | mini54 | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 8 | 0.018091 | 50951 | 1561 | 21.1 | 17.32 | 3.78 | 30.3 | d1 | completed |
| sqlglot__pr7136 |  | mid | 4 | luna | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 15 | 0.008012 | 240974 | 5348 | 64.1 | 57.35 | 6.65 | 24.0 | d1 | completed |
| sqlglot__pr7136 |  | mid | 4 | haiku | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 13 | 0.013318 | 261314 | 13911 | 73.4 | 62.06 | 11.32 | 23.9 | d1 | completed |
| sqlglot__pr7136 |  | mid | 4 | mini54 | model_failure | functional_fail | 0.5 | 1/2 | 0 | 0 | Submitted | 1 | 16 | 0.069521 | 267725 | 3837 | 44.2 | 36.04 | 7.86 | 23.8 | d1 | completed |
| sqlglot__pr7314 |  | easy | 12 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 10 | 0.002203 | 54086 | 1844 | 32.1 | 26.08 | 5.98 | 22.9 | d1 | completed |
| sqlglot__pr7314 |  | easy | 12 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 9 | 0.002492 | 46171 | 2317 | 17.7 | 13.02 | 4.63 | 22.5 | d1 | completed |
| sqlglot__pr7314 |  | easy | 12 | mini54 | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 11 | 0.026333 | 69401 | 2180 | 30.4 | 22.98 | 7.35 | 22.9 | d1 | completed |
| sqlglot__pr7394 |  | mid | 14 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 10 | 0.003714 | 70022 | 3441 | 49.0 | 39.93 | 8.97 | 32.1 | d1 | completed |
| sqlglot__pr7394 |  | mid | 14 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 14 | 0.006862 | 133937 | 7139 | 48.4 | 36.63 | 11.67 | 31.5 | d1 | completed |
| sqlglot__pr7394 |  | mid | 14 | mini54 | model_failure | functional_fail | 0.0 | 0/1 | 0 | 0 | Submitted | 1 | 23 | 0.052684 | 275630 | 4250 | 66.2 | 51.97 | 14.09 | 33.9 | d1 | completed |
| sqlglot__pr7395 |  | easy | 0 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 13 | 0.004211 | 102416 | 3222 | 41.5 | 35.67 | 5.72 | 24.0 | d1 | completed |
| sqlglot__pr7395 |  | easy | 0 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 5 | 0.002106 | 28294 | 1720 | 13.7 | 9.39 | 4.32 | 24.4 | d1 | completed |
| sqlglot__pr7395 |  | easy | 0 | mini54 | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 7 | 0.02702 | 58537 | 1417 | 19.0 | 14.21 | 4.71 | 23.9 | d1 | completed |
| sqlglot__pr7417 |  | mid | 15 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 15 | 0.006612 | 200783 | 4634 | 61.3 | 52.86 | 8.37 | 23.9 | d1 | completed |
| sqlglot__pr7417 |  | mid | 15 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 12 | 0.005073 | 113981 | 4532 | 31.8 | 24.34 | 7.46 | 22.8 | d1 | completed |
| sqlglot__pr7417 |  | mid | 15 | mini54 | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 10 | 0.034089 | 89308 | 2237 | 30.5 | 25.06 | 5.4 | 24.1 | d1 | completed |
| sqlglot__pr7450 |  | easy | 1 | luna | model_failure | functional_fail | 0.0 | 0/1 | 0 | 0 | Submitted | 1 | 15 | 0.005252 | 151693 | 3630 | 55.5 | 48.21 | 7.22 | 21.9 | d1 | completed |
| sqlglot__pr7450 |  | easy | 1 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 11 | 0.004599 | 100390 | 4052 | 27.3 | 21.62 | 5.63 | 21.8 | d1 | completed |
| sqlglot__pr7450 |  | easy | 1 | mini54 | model_failure | functional_fail | 0.0 | 0/1 | 0 | 0 | Submitted | 1 | 15 | 0.036421 | 144816 | 3219 | 41.1 | 34.79 | 6.27 | 23.3 | d1 | completed |
| sqlglot__pr7514 |  | mid | 5 | luna | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 16 | 0.006425 | 204581 | 3937 | 57.7 | 51.51 | 6.11 | 21.9 | d1 | completed |
| sqlglot__pr7514 |  | mid | 5 | haiku | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 12 | 0.006526 | 148764 | 5193 | 51.4 | 24.89 | 26.45 | 22.2 | d1 | completed |
| sqlglot__pr7514 |  | mid | 5 | mini54 | model_failure | functional_fail | 0.0 | 0/2 | 0 | 0 | Submitted | 1 | 9 | 0.030959 | 107243 | 2277 | 22.8 | 18.45 | 4.33 | 22.0 | d1 | completed |
| sqlglot__pr7597 |  | easy | 2 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 20 | 0.013118 | 460249 | 8369 | 111.4 | 101.14 | 10.08 | 21.9 | d1 | completed |
| sqlglot__pr7597 |  | easy | 2 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 13 | 0.004647 | 113243 | 3806 | 72.1 | 25.05 | 47.02 | 21.1 | d1 | completed |
| sqlglot__pr7597 |  | easy | 2 | mini54 | model_failure | empty_patch | 0.0 | 0/1 |  | 0 | RepeatedFormatError | 1 | 33 | 0.111121 | 730261 | 7224 | 86.3 | 72.61 | 13.48 |  | d1 | completed |
| sqlglot__pr7680 |  | mid | 6 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 28 | 0.013243 | 542638 | 7756 | 110.9 | 100.2 | 10.55 | 20.4 | d1 | completed |
| sqlglot__pr7680 |  | mid | 6 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 19 | 0.014608 | 368070 | 14605 | 128.4 | 68.7 | 59.59 | 20.7 | d1 | completed |
| sqlglot__pr7680 |  | mid | 6 | mini54 | model_failure | empty_patch | 0.0 | 0/1 |  | 0 | LimitsExceeded | 1 | 40 | 0.180655 | 873467 | 7698 | 91.8 | 80.62 | 10.92 |  | d1 | completed |
| sqlglot__pr7760 |  | easy | 3 | luna | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 15 | 0.004199 | 132915 | 3069 | 48.1 | 37.94 | 10.01 | 33.8 | d1 | completed |
| sqlglot__pr7760 |  | easy | 3 | haiku | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 6 | 0.002742 | 34738 | 2664 | 84.8 | 14.12 | 70.67 | 33.8 | d1 | completed |
| sqlglot__pr7760 |  | easy | 3 | mini54 | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 19 | 0.08896 | 243687 | 8976 | 71.4 | 55.49 | 15.69 | 33.6 | d1 | completed |
| sqlglot__pr7778 |  | mid | 16 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 12 | 0.004034 | 101282 | 3207 | 51.6 | 41.1 | 10.43 | 30.5 | d1 | completed |
| sqlglot__pr7778 |  | mid | 16 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 5 | 0.002133 | 24381 | 1945 | 15.3 | 9.98 | 5.34 | 30.9 | d1 | completed |
| sqlglot__pr7778 |  | mid | 16 | mini54 | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 10 | 0.033642 | 79476 | 2586 | 30.1 | 23.25 | 6.72 | 30.5 | d1 | completed |
| sqlglot__pr7786 |  | mid | 7 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 15 | 0.005079 | 155977 | 3382 | 56.2 | 47.72 | 8.4 | 33.3 | d1 | completed |
| sqlglot__pr7786 |  | mid | 7 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 11 | 0.005998 | 143578 | 4634 | 35.4 | 22.87 | 12.48 | 33.9 | d1 | completed |
| sqlglot__pr7786 |  | mid | 7 | mini54 | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 7 | 0.024103 | 52409 | 1387 | 624.6 | 619.09 | 5.46 | 32.4 | d1 | completed |
| sqlglot__pr7929 |  | mid | 8 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 15 | 0.007457 | 192065 | 6084 | 147.0 | 66.57 | 80.31 | 35.6 | d1 | completed |
| sqlglot__pr7929 |  | mid | 8 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 18 | 0.009356 | 242813 | 8953 | 147.9 | 56.3 | 91.45 | 35.8 | d1 | completed |
| sqlglot__pr7929 |  | mid | 8 | mini54 | model_failure | functional_fail | 0.0 | 0/1 | 0 | 0 | Submitted | 1 | 26 | 0.05191 | 252871 | 4703 | 74.4 | 57.85 | 16.35 | 36.2 | d1 | completed |
| sqlglot__pr8267 |  | easy | 13 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 11 | 0.002228 | 51226 | 1776 | 27.8 | 24.13 | 3.61 | 22.0 | d1 | completed |
| sqlglot__pr8267 |  | easy | 13 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 6 | 0.00194 | 31024 | 1505 | 11.4 | 8.61 | 2.75 | 22.0 | d1 | completed |
| sqlglot__pr8267 |  | easy | 13 | mini54 | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 8 | 0.013985 | 34586 | 1533 | 20.3 | 15.67 | 4.57 | 21.9 | d1 | completed |
| sqlglot__pr8733 |  | mid | 9 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 20 | 0.013822 | 468381 | 9736 | 715.0 | 704.77 | 10.1 | 35.4 | d1 | completed |
| sqlglot__pr8733 |  | mid | 9 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 15 | 0.012408 | 282470 | 12360 | 121.7 | 52.77 | 68.81 | 34.9 | d1 | completed |
| sqlglot__pr8733 |  | mid | 9 | mini54 | model_failure | empty_patch | 0.0 | 0/1 |  | 0 | RepeatedFormatError | 1 | 37 | 0.147651 | 931593 | 10625 | 107.6 | 92.89 | 14.28 |  | d1 | completed |
| sqlglot__pr8843 |  | mid | 17 | luna | model_failure | functional_fail | 0.5 | 1/2 | 0 | 0 | Submitted | 1 | 20 | 0.014532 | 404097 | 13421 | 141.8 | 132.07 | 9.61 | 34.2 | d1 | completed |
| sqlglot__pr8843 |  | mid | 17 | haiku | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 18 | 0.029549 | 663909 | 33307 | 211.3 | 150.05 | 61.18 | 33.9 | d1 | completed |
| sqlglot__pr8843 |  | mid | 17 | mini54 | model_failure | empty_patch | 0.0 | 0/2 |  | 0 | RepeatedFormatError | 1 | 24 | 0.081415 | 460765 | 5718 | 67.9 | 55.29 | 12.42 |  | d1 | completed |
| sqlglot__pr8938 |  | mid | 18 | luna | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 14 | 0.005873 | 176927 | 3514 | 47.8 | 41.04 | 6.63 | 37.3 | d1 | completed |
| sqlglot__pr8938 |  | mid | 18 | haiku | resolved | resolved | 1.0 | 1/1 | 0 | 0 | Submitted | 1 | 12 | 0.005257 | 124253 | 4457 | 33.1 | 22.91 | 10.13 | 35.4 | d1 | completed |
| sqlglot__pr8938 |  | mid | 18 | mini54 | model_failure | fail_and_regression | 0.0 | 0/1 | 1 | 0 | Submitted | 1 | 10 | 0.042836 | 96865 | 2038 | 30.6 | 24.0 | 6.53 | 36.9 | d1 | completed |
| sqlglot__pr9023 |  | mid | 19 | luna | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 15 | 0.008307 | 204923 | 7215 | 86.7 | 77.13 | 9.44 | 35.9 | d1 | completed |
| sqlglot__pr9023 |  | mid | 19 | haiku | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 15 | 0.011753 | 293502 | 10233 | 84.4 | 48.73 | 35.55 | 36.7 | d1 | completed |
| sqlglot__pr9023 |  | mid | 19 | mini54 | resolved | resolved | 1.0 | 2/2 | 0 | 0 | Submitted | 1 | 10 | 0.043736 | 112377 | 3339 | 29.6 | 24.12 | 5.38 | 36.8 | d1 | completed |

## Tasks on which the models differ

- sqlglot__pr7450: {'luna': 'functional_fail', 'haiku': 'resolved', 'mini54': 'functional_fail'}
- sqlglot__pr7597: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'empty_patch'}
- sqlglot__pr7136: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'functional_fail'}
- sqlglot__pr7514: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'functional_fail'}
- sqlglot__pr7680: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'empty_patch'}
- sqlglot__pr7929: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'functional_fail'}
- sqlglot__pr8733: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'empty_patch'}
- sqlglot__pr6884: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'empty_patch'}
- sqlglot__pr7394: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'functional_fail'}
- sqlglot__pr8843: {'luna': 'functional_fail', 'haiku': 'resolved', 'mini54': 'empty_patch'}
- sqlglot__pr8938: {'luna': 'resolved', 'haiku': 'resolved', 'mini54': 'fail_and_regression'}

## Patches to review by hand

- sqlglot__pr7450__haiku: resolved here but not by every model
- sqlglot__pr7450__mini54: category functional_fail
- sqlglot__pr7450__luna: category functional_fail
- sqlglot__pr7597__mini54: category empty_patch; exit status RepeatedFormatError
- sqlglot__pr7597__luna: resolved here but not by every model
- sqlglot__pr7597__haiku: resolved here but not by every model
- sqlglot__pr7136__haiku: resolved here but not by every model
- sqlglot__pr7136__mini54: category functional_fail
- sqlglot__pr7136__luna: resolved here but not by every model
- sqlglot__pr7514__mini54: category functional_fail
- sqlglot__pr7514__luna: resolved here but not by every model
- sqlglot__pr7514__haiku: resolved here but not by every model
- sqlglot__pr7680__luna: resolved here but not by every model
- sqlglot__pr7680__haiku: resolved here but not by every model
- sqlglot__pr7680__mini54: category empty_patch; exit status LimitsExceeded
- sqlglot__pr7929__mini54: category functional_fail
- sqlglot__pr7929__luna: resolved here but not by every model
- sqlglot__pr7929__haiku: resolved here but not by every model
- sqlglot__pr8733__luna: resolved here but not by every model
- sqlglot__pr8733__haiku: resolved here but not by every model
- sqlglot__pr8733__mini54: category empty_patch; exit status RepeatedFormatError
- sqlglot__pr6884__haiku: resolved here but not by every model
- sqlglot__pr6884__mini54: category empty_patch; exit status RepeatedFormatError
- sqlglot__pr6884__luna: resolved here but not by every model
- sqlglot__pr7394__mini54: category functional_fail
- sqlglot__pr7394__luna: resolved here but not by every model
- sqlglot__pr7394__haiku: resolved here but not by every model
- sqlglot__pr8843__mini54: category empty_patch; exit status RepeatedFormatError
- sqlglot__pr8843__luna: category functional_fail
- sqlglot__pr8843__haiku: resolved here but not by every model
- sqlglot__pr8938__luna: resolved here but not by every model
- sqlglot__pr8938__haiku: resolved here but not by every model
- sqlglot__pr8938__mini54: category fail_and_regression

## Measured

- Max overlapping shards: 20; max overlapping agents: 16
- First shard start 2026-11-16T05:37:08Z, last shard end 2026-11-16T05:57:13Z: 1204 s
- Shard time: sum 9816 s, longest 1203 s
- Preparation (sum over shards): environment 841.4 s, base images 552.2 s, task images 56.5 s, reference checks 572.6 s
- API cost estimate: runs $1.4342, pre-launch model checks $0.000241; sum of run budgets $21.0
- Shard time runs from the start of environment preparation to the shard's last step; runner queueing, checkout and the plan/precheck/aggregate jobs are not included. Overlap is computed from recorded start/end times.

## Shards

| tag | shard | n_tasks | n_slots_run | seconds | cpus | mem_gb | env_seconds | base_image_seconds | task_image_seconds | reference_check_seconds | base_builds | base_reuses | freeze_ok | disk_free_gb_end |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| d1 | 0 | 1 | 3 | 306 | 4 | 15.3 | 41.2 | 23.9 | 1.9 | 24.5 | 1 | 0 | True | 92.1 |
| d1 | 1 | 1 | 3 | 354 | 4 | 15.3 | 42.5 | 23.7 | 1.9 | 22.5 | 1 | 0 | True | 92.1 |
| d1 | 2 | 1 | 3 | 469 | 4 | 15.3 | 36.2 | 23.7 | 1.9 | 22.3 | 1 | 0 | True | 92.1 |
| d1 | 3 | 1 | 3 | 491 | 4 | 15.6 | 47.2 | 30.7 | 4.2 | 33.3 | 1 | 0 | True | 88.6 |
| d1 | 4 | 1 | 3 | 406 | 4 | 15.3 | 42.9 | 22.5 | 1.9 | 23.8 | 1 | 0 | True | 92.1 |
| d1 | 5 | 1 | 3 | 356 | 4 | 15.3 | 34.6 | 22.8 | 1.9 | 22.1 | 1 | 0 | True | 92.1 |
| d1 | 6 | 1 | 3 | 537 | 4 | 15.6 | 32.3 | 27.7 | 3.1 | 20.6 | 1 | 0 | True | 88.6 |
| d1 | 7 | 1 | 3 | 1003 | 4 | 15.6 | 48.3 | 30.0 | 4.2 | 33.9 | 1 | 0 | True | 88.6 |
| d1 | 8 | 1 | 3 | 676 | 4 | 15.6 | 52.6 | 32.5 | 4.3 | 36.4 | 1 | 0 | True | 88.6 |
| d1 | 9 | 1 | 3 | 1203 | 4 | 15.6 | 44.6 | 36.3 | 4.0 | 34.8 | 1 | 0 | True | 88.6 |
| d1 | 10 | 1 | 3 | 366 | 4 | 15.6 | 45.4 | 32.0 | 3.8 | 30.2 | 1 | 0 | True | 88.6 |
| d1 | 11 | 1 | 3 | 357 | 4 | 15.6 | 52.7 | 37.2 | 3.9 | 30.3 | 1 | 0 | True | 88.6 |
| d1 | 12 | 1 | 3 | 304 | 4 | 15.3 | 37.7 | 21.0 | 1.9 | 22.7 | 1 | 0 | True | 92.1 |
| d1 | 13 | 1 | 3 | 281 | 4 | 15.3 | 33.6 | 20.7 | 1.9 | 21.8 | 1 | 0 | True | 92.1 |
| d1 | 14 | 1 | 3 | 467 | 4 | 15.6 | 47.6 | 37.9 | 4.0 | 32.0 | 1 | 0 | True | 88.6 |
| d1 | 15 | 1 | 3 | 355 | 4 | 15.3 | 42.3 | 24.2 | 2.0 | 23.1 | 1 | 0 | True | 92.1 |
| d1 | 16 | 1 | 3 | 382 | 4 | 15.6 | 44.7 | 37.4 | 3.9 | 30.6 | 1 | 0 | True | 88.6 |
| d1 | 17 | 1 | 3 | 658 | 4 | 15.3 | 39.0 | 22.9 | 1.9 | 34.1 | 1 | 0 | True | 92.0 |
| d1 | 18 | 1 | 3 | 382 | 4 | 15.3 | 40.2 | 23.2 | 2.0 | 36.7 | 1 | 0 | True | 92.0 |
| d1 | 19 | 1 | 3 | 461 | 4 | 15.3 | 35.8 | 21.9 | 1.9 | 36.9 | 1 | 0 | True | 92.0 |
