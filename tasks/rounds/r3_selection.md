# Round 3 development set: selection record

Purpose: calibrate difficulty with 5 tasks per tier (easy / mid / hard) × 3 models. These 15
tasks and the 5 earlier ones are development tasks and are excluded from the final benchmark.

## Automatic filters (`tasks/select_round.py`, seed 20261115)

Input: 1123 merged 2026 PRs that change only `sqlglot/**.py` and `tests/**`.

| Filter | Reason |
|---|---|
| subject is `fix`/`feat` without `!` | `!` is upstream's marker for an intentional behaviour change; the old behaviour would have to be explained in the prompt |
| the PR only adds test lines, at least 6 | no existing expectation is rewritten; enough assertions to keep some out of the prompt |
| no later commit references the PR; not a revert | avoids reference patches that were later corrected |
| not already a development task | |

344 PRs remain: easy 125 (49 with a linked issue), mid 153 (41), hard 66 (25).
Tiers by size of the reference change: hard = 51–150 changed lines, or ≥ 3 files with ≥ 25 lines;
easy = ≤ 10 lines in one file; mid = the rest up to 50 lines. PRs whose description links an
issue are ranked first; at most 2 per source area and 3 per month within a tier.

## Manual exclusions after reading the hidden tests (before any model was run)

The shortlist (`r3_shortlist.json`) was taken in order. A PR was skipped only for one of two
reasons, both about whether a behaviour-only prompt can determine the hidden assertions:

| PR | Tier | Reason |
|---|---|---|
| 8896 | hard | hidden test asserts internal AST argument names and a specific warning text |
| 8588 | hard | hidden test asserts internal node classes and argument names (`exp.Partition`, `subpartition`) |
| 7690 | hard | hidden test asserts a new expression class introduced by the reference patch |
| 8524 | hard | expected output for negative indexes is one specific long `CASE` expression among many correct ones |
| 8995 | hard | fixture encodes a conservative allow-list of expression kinds that cannot be stated without giving the implementation |
| 8972 | hard | fixture encodes about 30 scope-visibility cases; outputs not derivable from a short behavioural rule |

Because the first 8 hard candidates left only three usable ones, the hard pool was listed
further (same script, `--per-tier 26 --per-area 5`) and the next PRs whose tests are pure
round-trip/transpile assertions were taken: 7649 and 8044 (7638 as a spare). Two of the five
hard tasks therefore have no linked issue; their prompts are based on the PR description.

Consequence to state in the report: the hard tier is biased towards syntax-support and
transpilation tasks with string-comparable outputs, and away from optimizer-policy changes.
A candidate filter for the final set follows from this: reject PRs whose added test lines
reference `.args[`, `assertIsInstance`, or expression classes.

## Selected tasks

| Tier | PRs |
|---|---|
| easy | 8762, 8769, 8825, 8260, 8994 (spare 8879) |
| mid | 8284, 8369, 8905, 8632, 8952 (spare 9043) |
| hard | 7263, 8596, 6876, 7649, 8044 (spare 7638) |

A spare replaces a task only if that task fails validation (base fails / reference passes) or
its prompt examples fail the execution check.

## Prompt rules (version 2)

1. Source: the linked issue and the PR description; the hidden tests are used only to check that
   the prompt determines the expected outputs.
2. Behaviour only: no file names, no function names of the fix, no description of the fix.
3. At most 2 examples per distinct output pattern; every pattern that the hidden tests check is
   either shown once or stated as a rule. Other hidden assertions are unseen inputs of the same
   patterns.
4. Every example is executed (`tasks/verify_prompt_examples.py`): it must not hold on the base
   state and must hold with the reference patch. Results: `hidden/<id>/prompt_examples_check.json`.
5. Prompts were drafted by an AI assistant from the upstream texts and are subject to human spot
   checks; this is disclosed in the report.

## Findings while preparing the set

- All 18 built tasks (15 + 3 spares) validated: base fails, reference passes twice, no flaky
  tests, no reference failures (`logs/cloud/r3_build/`).
- The example check caught a defect in an upstream reference patch: with PR 6876 applied,
  `sqlglot.transpile(...)` writes parameter modes twice (`OUT b INT OUT`), while the path used by
  the upstream tests (`parse_one(...).sql(...)`) is correct. Upstream fixed this later in PR 9020,
  which does not cite 6876, so the "referenced by a later commit" filter could not see it. The
  task is kept (its hidden tests are correct); its examples use the tested path.
- Five prompt statements describe behaviour that must be preserved rather than the bug; they are
  marked `holds_on_base` and are checked to hold both before and after the fix.
