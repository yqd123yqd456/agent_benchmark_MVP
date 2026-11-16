# Acceptance table

Audit date 2026-11-16. Status values: **verified** (checked against files or by running it),
**incomplete** (part exists, part is missing), **blocked** (waits for something outside this
audit), **not checked**. "A script exists" is never counted as "it was run".

## Assessment requirements

| # | Requirement | Status | Evidence | What is missing |
|---|---|---|---|---|
| 1 | Public GitHub repository with ≥ 1,000 merged PRs | verified | tobymao/sqlglot, public, 5,078 merged PRs by the GitHub search API on 2026-11-16 | — |
| 2 | Evaluation environment(s) with automatic evaluation of model changes | verified for the 69 complete tasks (from recorded evidence) | `environment/`, `eval/evaluate.py`; recorded base/reference validation per task; 129 model patches graded; both base images rebuilt from the pinned files by this audit and matched to the expected dependency freeze | No task image was rebuilt and no validation rerun by this audit (needs Linux/WSL, see `SMOKE.md`) |
| 3 | 100 tasks, each with a starting state and a prompt | **incomplete** | `tasks/manifest.json`: 69 complete, 31 pending | 30 clean easy/mid tasks not pushed; 1 open slot; set not frozen |
| 4 | Automatic scoring into [0, 1] | verified | `eval/evaluate.py` `grade()`; unit tests; self-check records; every graded record has `score` in [0, 1] | Equivalent-solution audit not done |
| 5 | mini-swe-agent on ≥ 3 models/configurations over the tasks | **incomplete** | mini-swe-agent 2.4.6; 3 conditions × 43 tasks = 129 records under one grader | 48 records for 16 round-5 tasks (run in progress); 30 for the 10 new clean tasks; 93 for the pending slots |
| 6 | Short report | **incomplete** | `REPORT.md` (about 1,850 words) with interim numbers | Final numbers after items 3 and 5 |
| 7 | AI-use declaration, role, development chat logs | **incomplete** | `ai_disclosure/README.md`; 38 local transcripts exported and redacted | Cloud/Codespace Claude Code sessions and web chats not exported; owner review of the Codex sessions |
| — | Deliverable ≤ 10 MB or Drive link | **blocked** | Archives built locally; sizes in `dist/PACKAGES.json` | No Drive upload (no permission for this audit); link to be added by the owner |

## 100 × 3 completeness

| | luna (`openai/gpt-6-luna`) | haiku (`anthropic/claude-haiku-5-5`) | mini54 (`openai/gpt-5.4-mini`) |
|---|---|---|---|
| Expected | 100 | 100 | 100 |
| Valid model score | 43 | 43 | 43 |
| – resolved | 29 | 38 | 11 |
| – model failure | 14 | 5 | 32 |
| – of which step-limit stop | 2 | 0 | 2 |
| – of which tool-format stop | 0 | 1 | 3 |
| – of which wall-time, cost or budget stop | 0 | 0 | 0 |
| Infrastructure error | 0 | 0 | 0 |
| Missing run on a complete task | 26 | 26 | 26 |
| Task pending | 31 | 31 | 31 |

Source: `results/summary.json`. Total 129 of 300. Other recorded conditions, never mixed in:
`anthropic/claude-sonnet-5-5` on 20 development tasks (20 resolved).

## Task inventory

| Class | Count | Tasks |
|---|---|---|
| Instance files in the repository | 87 | 71 single-PR, 16 composite |
| Complete and selected | 69 | 15 tiered singles, 14 + 16 hard singles, 14 composites, 10 clean easy/mid (batch A) |
| Complete, in reserve (overlap with a composite) | 8 | `pr6671`, `pr6728`, `pr6814`, `pr7796`, `pr8202`, `pr8674`, `pr8682`, `pr8694` |
| Complete, in reserve (early development) | 5 | `pr6665`, `pr7631`, `pr8007`, `pr8389`, `pr9088` |
| Incomplete (no prompt) | 3 | `pr7638`, `pr8879`, `pr9043` |
| Excluded | 2 | `w8031_8018` (broken reference state), `w9026_9024` (retired, replaced) |
| Duplicate task ids | 0 | — |
| Upstream PRs used by two selected tasks | 0 | after the overlap rule; 12 PRs are shared across all 87 instances |
| Built but removed before validation finished (round 5) | 6 | listed in `tasks/rounds/r5_stop_snapshot.json`; need a rebuild |

## Comparability of the records

| Aspect | Finding |
|---|---|
| Models | One model id per condition in every record used |
| Harness | mini-swe-agent 2.4.6, same config file, runtime protocol v2 for every record used |
| Limits | 40 steps / 900 s for single-PR tasks; 150 steps / 2400 s for composites (by design; report by kind) |
| Budget caps | Differ by round and model (soft caps). No record used was stopped by a budget cap; the one round where a cap bit was aborted and rerun |
| Grader | Runs were graded with 1.3 or 1.4; all 1.3 records were re-graded offline with 1.4 and none changed |
| Task versions | Records match the manifest task version; old versions are not used |
| Runner | GitHub Actions and Codespaces; outcomes comparable, wall times not |
| Repeats | 30 task × model pairs have two eligible runs; 2 disagree on resolved; the earliest is used |

## Checks run by this audit

| Check | Result |
|---|---|
| `check_submission.py` (manifest, checksums, isolation, tables, links, paths, secrets over 10,500 files) | 15 passed, 3 warnings (pending tasks, missing records, `pr8026` validation flag), 0 failed |
| Secret scan | No credential pattern in code, documents, trajectories or logs |
| Offline re-grade of 121 records with grader 1.4 | 0 category changes |
| Rebuild both base images from the pinned files; compare `pip freeze` with the expected files | Same package set and versions, Python 3.12.16 (`SMOKE.md`) |
| Rebuild and re-validate one task (`scripts/reproduce_one.sh 9088`) | **Failed on this Windows host** at the task-image step (path handling under native Windows Python); needs Linux/WSL; not verified by this audit |
| Rebuild of all task images, rerun of all validations, any model run | **not done** |

## Open items

For the task-building threads:

1. Push the remaining 30 clean easy/mid tasks with full material and validation (batch A, 10
   tasks, arrived on `claude/clean50-a` and is merged); say which 10 existing tasks belong to the
   "clean 50", so that their exposure can be recorded.
2. Decide the open slot: one more new task, or re-admit one reserve task.
3. Rebuild or drop the six round-5 candidates that were removed before validation finished.
4. Optional: re-validate with two base runs the 32 tasks that have one (15 round-3 singles, 14
   round-4 hard singles, `w8874_8859`, `w8795_8694`, `w6728_6679`).
5. Review `pr8026` (85 target tests behind one import), `pr7990` and `pr8972` (no model resolves
   them; prompt not independently checked).

For the run threads:

6. Commit the evidence of the round-5 Actions run and the composite replicate in the standard
   layout (`runs/<round>/`, `results/<round>/` with `_summary/summary.json`).
7. Run the three conditions on the 10 batch-A tasks and on every further new task under `configs/final_protocol.json`
   (grader 1.4, mini-swe-agent 2.4.6, limits by kind).

For the project owner:

8. Freeze the manifest and the protocol (set `"status": "frozen"`), then regenerate the tables.
9. Export the cloud and Codespace chat sessions; review the Codex sessions in the chat-log archive.
10. Upload the archives and put the Drive link in `README.md`.
11. Optional before the freeze: one alternative correct solution per task; a human pass over the
    round-5 prompts.
