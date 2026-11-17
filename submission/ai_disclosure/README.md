# AI use in this project

AI coding assistants were used throughout. This page says where, and what a human checked.

| Area | AI role | Human role |
|---|---|---|
| Research and plan (`research/`) | Searched and summarised prior work, proposed the design | Chose sqlglot, the harness and the models |
| Code (`eval/`, `bench/`, `tasks/`, `scripts/`, workflow) | Written with Claude Code and Codex | Reviewed behaviour through reports and results; no line-by-line code review |
| Task mining and builds | Ran the candidate filters and builds | Set tiers, counts and stop points |
| Prompts | 75 of 100 drafted by AI from the PR, the patch and the tests; examples executed automatically | Human review is not recorded |
| Grader audits (`docs/grading_review.md`, `docs/r4_composite_audit.md`) | Built wrong variants, found a false accept and fixed it | Read the audits and decided what to change |
| Model runs | Launched and monitored runs within approved budgets | Approved models, budgets and reruns |
| Failure analysis | Read test output and patches and assigned causes | Not independently verified |
| Report and result scripts (`submission/`) | Drafted with Claude Code | Final wording and decisions on the task set |

Two kinds of records must not be confused:

- **Development logs**: conversations between the author and the assistants, in
  `docs/conversation_logs/` and `chat_logs/` here. Local paths and names are redacted.
- **Model trajectories**: what the evaluated models did on benchmark tasks, under `runs/`.
  They are benchmark data, not a record of how the benchmark was built.
