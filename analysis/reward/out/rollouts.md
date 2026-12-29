# Multi-rollout round r6_rollouts_gha_20261229_054939

112 runs = 14 composite tasks x 8 rollouts of GPT-5.4 mini. Resolved: 0. Categories: {'empty_patch': 16, 'eval_timeout': 2, 'fail_and_regression': 55, 'functional_fail': 38, 'regression': 1}. Estimated API cost: $17.62. Environment episodes: 112 files, 3830 steps, 0 invalid.

## Per reward (14 groups of 8)

| reward | groups | zero_variance_groups | groups_with_variance | mean_within_group_std | median_within_group_std | mean_distinct_values_per_group | runs_with_positive_reward | runs_with_negative_reward | mean_reward | usd_per_group_with_variance |
|---|---|---|---|---|---|---|---|---|---|---|
| binary | 14 | 14 | 0 | 0.0 | 0.0 | 1 | 0 | 0 | 0.0 |  |
| graded_score | 14 | 3 | 11 | 0.0851 | 0.0744 | 2.07 | 24 | 0 | 0.0677 | 1.6 |
| regression_aware | 14 | 0 | 14 | 0.4389 | 0.4615 | 4.29 | 24 | 55 | -0.356 | 1.26 |
| partial | 14 | 1 | 13 | 0.1308 | 0.1186 | 3.14 | 57 | 0 | 0.144 | 1.36 |
| requirement | 14 | 2 | 12 | 0.1433 | 0.1405 | 2.5 | 51 | 0 | 0.1695 | 1.47 |
| requirement_graded | 14 | 5 | 9 | 0.1029 | 0.1102 | 1.79 | 22 | 0 | 0.0852 | 1.96 |

## Per task

`target_tests_passed_r1_to_r8`: target tests passed in each rollout; `R` = the patch regresses, `-` = no test result (empty patch or evaluation timeout). `std_*`: population standard deviation of that reward over the 8 rollouts.

| task | target_tests | requirements | earlier_single_run | target_tests_passed_r1_to_r8 | regressing_runs | std_binary | std_graded_score | std_partial | std_requirement_graded |
|---|---|---|---|---|---|---|---|---|---|
| w6650_6671 | 4 | 7 | 1/4 R | 0R 0R 0R 1R 0R 1R 1R - | 7 | 0.0 | 0.0 | 0.121 | 0.0 |
| w6728_6679 | 5 | 4 | 5/5 | 1R 3 3 3 1 4 0 3 | 1 | 0.0 | 0.29 | 0.26 | 0.306 |
| w6768_6761 | 4 | 7 | 0/4 | 1R 0R 1R - 1 0 - 0 | 3 | 0.0 | 0.083 | 0.121 | 0.142 |
| w6807_6814 | 6 | 6 | 0/6 R | - 0R 0R 0 0 0R - 0 | 3 | 0.0 | 0.0 | 0.0 | 0.0 |
| w6987_6991 | 4 | 4 | 3/4 R | 1R 1 4R 2R 1 1 0 1 | 3 | 0.0 | 0.125 | 0.278 | 0.125 |
| w7108_7115 | 8 | 4 | 5/8 | 4R 0R 1 1R 5 2R 1 2R | 5 | 0.0 | 0.202 | 0.198 | 0.242 |
| w7792_7794 | 8 | 6 | 0/8 | 0 2 1R - 1R 0R 0 1R | 4 | 0.0 | 0.083 | 0.087 | 0.11 |
| w8208_8202 | 5 | 4 | 1/5 | 0R 1 2R 0R 0R 0R 0R 3R | 7 | 0.0 | 0.066 | 0.218 | 0.165 |
| w8667_8674 | 12 | 8 | 0/12 R | 1R - - - 2R 3R 1R 4R | 5 | 0.0 | 0.0 | 0.117 | 0.0 |
| w8679_8682 | 8 | 4 | 0/8 R | 0R 0R 0R 2R 1R 2 - 0R | 6 | 0.0 | 0.083 | 0.107 | 0.0 |
| w8778_8788 | 13 | 5 | 1/13 | 0 - 2R 0 0R 1R 3R 1 | 4 | 0.0 | 0.025 | 0.081 | 0.066 |
| w8795_8694 | 7 | 4 | 1/7 | - - 0 - 1 - 1R 0 | 1 | 0.0 | 0.047 | 0.062 | 0.0 |
| w8874_8859 | 5 | 4 | 2/5 | - 1 1R 1R 1 2 2R 1 | 3 | 0.0 | 0.139 | 0.12 | 0.174 |
| w9020_9024 | 7 | 3 | 1/7 | - 0R 0R 0 1R 0R 1 - | 4 | 0.0 | 0.047 | 0.062 | 0.11 |
