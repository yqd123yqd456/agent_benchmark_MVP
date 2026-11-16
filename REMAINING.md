# What is not done yet

State on 2026-11-16, after all work branches were merged into `master`. The benchmark itself is
complete: 100 tasks, 300 of 300 task × model records, grader 1.4, no infrastructure error
(`submission/results/summary.md`). The submitted package is `sqlglot_bench_submission.zip`
(built by the submission audit; not tracked in git).

## Report and documents

1. `submission/REPORT.md` names only Claude Code in the AI-assistance section. Codex was also used
   (35 of the 38 exported development sessions); the sentence should say so.
2. Four internal documents still carry interim numbers (92 tasks / 216 records) and were not
   updated after the last 8 tasks were added: `submission/ACCEPTANCE.md`, `submission/tasks/HISTORY.md`,
   `submission/REGRADE.md`, `submission/SMOKE.md`. They are not in the submitted package.
   `submission/REPORT.md`, `submission/README.md`, `submission/PROCEDURE.md` and the generated tables
   are current.
3. The manifest and protocol are complete but still marked `proposed_not_frozen`
   (`submission/tasks/selection_rules.json`, `submission/configs/final_protocol.json`).

## Evidence

4. The composite replicate run on GitHub Actions (workflow run 43803133386, 14 composites × 3
   models) finished but its artifacts were never committed. It does not enter the tables (the
   earliest run is used) but would document run-to-run variance.
5. Raw evidence archive (trajectories, patches, logs, about 55 MB) and the development chat-log
   archive (about 22 MB, local `dist/` only) are not uploaded anywhere. No Drive link exists.
6. Development chat logs: cloud and Codespace Claude Code sessions and any web conversations are
   not exported. The Codex export matched every session that mentions the project folder and has
   not been reviewed by the owner before sharing.

## Validation gaps (disclosed in the report, not fixed)

7. From-scratch rebuild on Linux and the grader self-check were run on a sample of 7 tasks only
   (`submission/VERIFY.md`).
8. 33 tasks were validated with one base-state run instead of two.
9. Alternative correct solutions were audited only on a few clean tasks; most tasks have none.
10. 75 of 100 prompts were drafted by AI; no human review is recorded.
11. Every task × model was run once; 6 of 75 repeated pairs changed outcome.
12. Benchmark is near saturation for Haiku (94 of 100); harder tasks are the main next step.

## Task pool leftovers (not in the 100)

13. 12 clean batch-B tasks (positions 9–20 of `tasks/rounds/clean50_b.txt`) are complete and were
    run, but are outside the selected set.
14. `sqlglot__pr7638` has no prompt; six round-5 candidates were removed before validation
    finished (`tasks/rounds/r5_stop_snapshot.json`).

## Repository and accounts

15. The repository's default branch on GitHub is still `claude/amazing-hawking-eppntg`; switch it
    to `master` in Settings → General if wanted. Older work branches are left in place.
16. Codespace `musical-spork` was still running at the time of writing; stop or delete it at
    github.com/codespaces when no thread uses it.
17. `scripts/build_base.sh` does not pass `--load`; on hosts whose default buildx builder uses the
    `docker-container` driver, set `BUILDX_BUILDER=default` first.
