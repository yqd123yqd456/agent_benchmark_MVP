# clean50a_gha_20261116_053527: 20 clean easy/mid single-PR tasks x Luna / Haiku / GPT-5.4 mini

Clean batch A (`tasks/rounds/clean50_a.txt`): 8 easy and 12 mid single-PR tasks by size of the
reference change, one run per model and task (60 runs). Prompts were drafted by AI.

- Workflow run 43811230611, code 4044770bfc90904762ab84ae142e05eafda830c4, one dispatch (d1), no
  rerun. Three earlier dispatches of the same day (43811082957, 43811086331, 43811089439) were
  cancelled within a minute and produced no records.
- Manifest `tasks/rounds/clean50_a_actions.json`: 20 shards, one task each; step limit 40, agent
  wall time 900 s, 180 s per command; budgets per run: Luna 0.10, Haiku 0.10, mini54 0.85 USD.
- Grader 1.4, runtime protocol v2, mini-swe-agent 2.4.6. Grading with 2 pytest workers (2 CPUs, 4 GiB).
- Full tables: `summary.md` / `summary.json`; assignment: `assignment.json`, plan: `plan_d1.json`.
- Evidence placed in the repository layout by the submission audit from the run's artifacts
  (downloaded with `gh run download 43811230611`); nothing was edited.

## Result

60/60 runs have a valid model score. infra_error 0, budget_exceeded 0, no retry of a run.

| Model | Resolved | Cost estimate (USD) | API calls |
|---|---|---|---|
| Luna | 18/20 | 0.136 | 301 |
| Haiku | 20/20 | 0.147 | 230 |
| GPT-5.4 mini | 9/20 | 1.151 | 337 |

GPT-5.4 mini exit statuses: 15 submitted, 4 repeated tool-format errors, 1 limit stop.
Cost is litellm's estimate from reported token usage; it is not an invoice.

## Other records of the same tasks

15 of these tasks were also run locally with the same models and limits before this workflow
(`c50a_run1_20261116_050152`, tasks 1–5; `c50a_run2_20261116_051718`, tasks 6–15). The final
tables use the Actions records for every task that has one (project owner's decision of
2026-11-16, see `submission/configs/final_protocol.json`); the local records are reported as
repeats.
