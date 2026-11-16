# Archive: clean50-A tasks 16-20 from GitHub Actions run 43811230611

Run `clean50a_gha_20261116_053527` (workflow `bench-matrix`, run 43811230611, code `d63075f`), dispatch `d1`.
This archive holds only the 15 combinations of the five clean50-A tasks that were not run on Codespaces
(PRs 7136, 7450, 7929, 9023, 7417 x mini54 / Haiku / Luna). The other 45 combinations of that run are not included here;
tasks 1-15 were run separately on Codespaces (branches `claude/clean50-a-run1`, `claude/clean50-a-run2`).

Each directory is one artifact `bench-clean50a_gha_20261116_053527-d1-<task>__<condition>`, unpacked at the repository root
(`runs/`, `results/`, `logs/actions/`, `dataset/`). Downloaded 2026-11-16 while shard-09 of the run was still in progress;
all 15 artifacts listed here were complete. Grader 1.4.

| task | condition | exit | category | F2P | P2P not passed | calls | cost USD |
|---|---|---|---|---|---|---|---|
| pr7136 | haiku | Submitted | resolved | 2/2 | 0 | 13 | 0.0133 |
| pr7136 | luna | Submitted | resolved | 2/2 | 0 | 15 | 0.0080 |
| pr7136 | mini54 | Submitted | functional_fail | 1/2 | 0 | 16 | 0.0694 |
| pr7417 | haiku | Submitted | resolved | 1/1 | 0 | 12 | 0.0050 |
| pr7417 | luna | Submitted | resolved | 1/1 | 0 | 15 | 0.0066 |
| pr7417 | mini54 | Submitted | resolved | 1/1 | 0 | 10 | 0.0339 |
| pr7450 | haiku | Submitted | resolved | 1/1 | 0 | 11 | 0.0045 |
| pr7450 | luna | Submitted | functional_fail | 0/1 | 0 | 15 | 0.0052 |
| pr7450 | mini54 | Submitted | functional_fail | 0/1 | 0 | 15 | 0.0363 |
| pr7929 | haiku | Submitted | resolved | 1/1 | 0 | 18 | 0.0093 |
| pr7929 | luna | Submitted | resolved | 1/1 | 0 | 15 | 0.0074 |
| pr7929 | mini54 | Submitted | functional_fail | 0/1 | 0 | 26 | 0.0518 |
| pr9023 | haiku | Submitted | resolved | 2/2 | 0 | 15 | 0.0117 |
| pr9023 | luna | Submitted | resolved | 2/2 | 0 | 15 | 0.0083 |
| pr9023 | mini54 | Submitted | resolved | 2/2 | 0 | 10 | 0.0436 |

Each model ran each task once on a GitHub-hosted runner; timings are not comparable with the Codespaces runs.
