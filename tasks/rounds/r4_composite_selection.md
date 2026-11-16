# Round 4 composite development set: selection record

A composite task is a window of k consecutive merged PRs on `main`. Start state = the code
before the first PR; reference = the code after the last PR; hidden tests = all test changes of
the window; the prompt has one part per PR; a run is resolved only if every FAIL_TO_PASS test
passes and no PASS_TO_PASS test regresses. The partial score (fraction of FAIL_TO_PASS tests)
is informative here because each task has 2–13 such tests.

Why: on single-PR tasks Luna and Haiku resolved 9/10 (easy+mid) and 10/10 (hard), so single
PRs do not separate models, whatever their size.

## Selection (`tasks/select_windows.py`)

- Anchors: hard-tier PRs (51–150 changed lines, or ≥ 3 files with ≥ 25 lines), `fix`/`feat`
  without `!`, ≥ 3 added test lines, tests that do not assert internals, not referenced by a
  later commit, not a development task.
- Other members (`--relaxed-members`): any `fix`/`feat` PR that changes only `sqlglot/` and
  `tests/`, ≤ 150 source lines, not referenced later. They may carry the `!` marker or assert
  internal names; the prompt then states the old/new behaviour or the required interface.
- 11 windows of sizes 4/6/8 (seed 20261116), then 4 more of sizes 5/4 from unused PRs (seed 7).

## Result

15 windows built; all 15 pass "base fails / reference passes" with no flaky tests
(`logs/cloud/r4_build/`). One is excluded:

| Window | Reason |
|---|---|
| `sqlglot__w8031_8018` | with the reference applied, `tests/test_optimizer.py` fails at collection (1 reference failure, 89 FAIL_TO_PASS entries) — not a clean task |

The 14 selected tasks (`r4_composite.txt`, details in `r4_composite.json`) cover 4–8 PRs each,
34–266 changed source lines over 4–23 files, 2–13 FAIL_TO_PASS tests, and the intents
syntax support, transpile semantics, dialect fixes, optimizer/type annotation and crash fixes,
with fix dates from January to November 2026.

## Prompts

Drafted by AI assistants from the upstream issues and PR descriptions under prompt rules
version 2 (`r3_selection.md`), one section per PR. All 120 examples quoted in the 14 prompts
were executed: each fails on the start state and holds with the reference
(`logs/cloud/r4_build/verify_examples.log`, `hidden/<id>/prompt_examples_check.json`).
No human has reviewed these prompts yet.

Known weak points reported by the drafters (to check when attributing failures):
- Some parts are long (up to about 550 words) because the hidden tests check many output shapes.
- Parts whose hidden tests already pass on the start state add no discrimination
  (e.g. `VERSION()` round trips in `w6987_6991`, a compiled-build-only leak in `w9026_9024`).
- A few outputs are described by rule rather than shown in full (long BigQuery/pretty-printed
  strings in `w8667_8674`, map/backtick/StarRocks shapes in `w9026_9024` part 3, nested
  aggregate cases in `w8795_8694` part 4). A failure there may be prompt ambiguity, not a model error.

## Run settings

`scripts/round4_start.sh`: step limit 150, agent wall time 2400 s, budgets 4 USD per cheap model
and 15 USD for Sonnet for the whole list (per-task cost limit = 95 % of the remainder / tasks).
These limits are untested on composite tasks.
