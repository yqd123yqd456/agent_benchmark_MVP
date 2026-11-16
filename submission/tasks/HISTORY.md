# How the task set was formed and changed

This file records every step that shaped the task set, including the ones taken after looking at
model results. Sources are the committed selection notes under `tasks/rounds/`, the audit notes
under `docs/` and the git history. The manifest itself is generated from
[selection_rules.json](selection_rules.json) by `submission/scripts/build_manifest.py`.

## Timeline

| Step | What was built | Selection basis | What model results were seen afterwards |
|---|---|---|---|
| Early dev (5 tasks) | `pr6665`, `pr7631`, `pr8007`, `pr8389`, `pr9088` | First hand-picked bug-fix PRs. Prompts were written with the hidden tests in view. | Used to debug the grader (1.0 → 1.2), the runtime (v1 → v2) and the agent prompt; several Luna/Haiku runs each. |
| Round 3 (15 tasks) | 5 easy / 5 mid / 5 hard single-PR tasks | Tier = size of the reference change (`tasks/rounds/r3_selection.md`). | Luna and Haiku in local rounds, then all 20 development tasks again on GitHub Actions with Luna, Haiku and Sonnet (58 of 60 resolved). |
| Round 4 hard singles (15 tasks) | Larger single-PR tasks | Size of the reference change (`tasks/rounds/r4_hardsingle_selection.md`). Chosen **because round 3 was close to the ceiling**. | Luna 9/15, Haiku 12/15 (grader 1.3), later gpt-5.4-mini 1/15. |
| Round 4 composites (16 built, 14 kept) | 3–8 consecutive merged PRs as one task | Windows of consecutive PRs (`tasks/rounds/r4_composite_selection.md`). Chosen to lower the pass rate further. | One pilot run per model (and a second replicate started later). |
| Composite audit | Grader 1.4; admission rule tightened | `docs/r4_composite_audit.md` | `w6987_6991` got supplementary hidden tests (task version 2) after an omission variant was accepted. `w9026_9024` was retired and replaced by `w9020_9024`. `w8031_8018` stayed excluded. |
| Round 5 hard singles (23 validated) | Filtered hard single-PR tasks from the remaining pool | Size and type filters (`tasks/rounds/r5_hardsingle_selection.md`, ledger in `r5_hardsingle_ledger.json`). Prompts drafted by AI, not reviewed by a human. | Run in progress when this file was written. |
| Clean easy/mid (40 planned) | Batch A: 10 tasks (6 easy, 4 mid) on branch `claude/clean50-a`, merged at `9d436d7`; 30 more being built | Seeded selection with a size rule (`tasks/rounds/clean50_a.json`). | None: no model run recorded. |

## Adjustments made after seeing results (disclosure)

- The hard-single and composite groups exist because the first tiered tasks were nearly saturated.
  The harder groups were therefore selected with knowledge of model pass rates on easier tasks.
  They were selected by size of the reference change and by PR adjacency, not by per-task model
  outcomes, but they are not a random sample of sqlglot PRs.
- Step and wall-time limits differ by task kind (single 40 steps / 900 s, composite 150 steps /
  2400 s). The composite limits were set before the composite pilot; the single-task limits were
  fixed in round 2.
- One composite task was corrected (`w6987_6991` v2) and one was replaced (`w9026_9024` →
  `w9020_9024`) after the audit. Records of the old task versions are not used.
- An aborted gpt-5.4-mini round (`mini54_20261116_034221_*`) hit a per-task cost cap earlier than
  the step limit that applied to the other models. It was stopped after about two minutes and the
  whole round was rerun with a larger budget. Its seven graded attempts are kept as evidence and
  are never used.
- The record-selection rule in `submission/configs/final_protocol.json` was written down after
  rounds 2–4 had been inspected. It picks the earliest eligible run and never the best one.

## Rules applied by this audit (2026-11-16)

1. A task must be listed in a selection group; files in `tasks/instances/` are not picked up
   automatically.
2. A task must be complete: instance file, non-empty prompt, hidden tests, reference patch,
   recorded validation with a failing base state and a passing reference state.
3. One upstream PR may back only one selected task. Where a single-PR task is also a member of a
   composite task, the composite is kept and the single task moves to the reserve list. This
   removes 8 complete single-PR tasks (`pr6671`, `pr6728`, `pr6814`, `pr7796`, `pr8202`, `pr8674`,
   `pr8682`, `pr8694`).
4. The five early development tasks are in the reserve list, as declared when they were built.
5. A composite task counts as one task whatever its number of member PRs.

Result: 69 complete tasks selected, 13 complete tasks in reserve, 5 excluded. 31 slots are
pending (30 clean easy/mid tasks from the other threads and one open slot). The set is **not
frozen**.

## Known weaknesses of the selected tasks

- The 59 selected tasks from rounds 3–5 were run by models before this manifest existed, so none
  of them is a held-out task. The 10 batch-A tasks have no recorded model run.
- `pr8026`: the hidden test file does not import on the start state, so all 85 FAIL_TO_PASS tests
  move together and the partial score carries no information for this task.
- 32 selected tasks were validated with one base run instead of two (two reference runs each):
  the 15 round-3 singles, the 14 round-4 hard singles and three composites (`w8874_8859`,
  `w8795_8694`, `w6728_6679`). The manifest records the run counts per task.
- Five composite sub-requirements have assertion-level evidence only (no executed omission
  variant), see `docs/r4_composite_audit.md`.
- Equivalent-but-different correct solutions were not tested for any task.
- The 23 round-5 prompts and the composite prompts were drafted by AI; the round-5 prompts were not
  reviewed by a human.
