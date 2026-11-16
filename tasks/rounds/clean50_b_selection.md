# clean50 batch B: 20 clean easy/mid single-PR tasks

Prepared 2026-11-16 in a cloud container (4 vCPU, 15 GB). Development expansion set, **not
held-out**. No model API was called, no benchmark run was started, no paid resource was created.

## Baseline

| Item | Value |
|---|---|
| Worktree | `/home/user/agent_benchmark_MVP/.claude/worktrees/clean50-b` (the suggested sibling directory `agent_benchmark_MVP_clean50_b` cannot be entered by this session; the worktree was moved here) |
| Branch | `claude/clean50-b` |
| Start commit | `b9d25ed` (`origin/claude/amazing-hawking-eppntg` at 04:41 UTC) |
| Grader | `eval/evaluate.py` `EVAL_VERSION = "1.4"`, unchanged |
| Upstream | `tobymao/sqlglot` `origin/main` at the commit stored in `clean50_b_pool.json` |
| Thread A | no branch or manifest of thread A was on the remote when this batch was selected, so its baseline could not be compared and no duplicate check against its candidates was possible. Overlap is avoided by category only (below). **To do when A is pushed: compare PR numbers.** |

Nothing outside this branch was modified. No shared grader/runtime file, no existing task, no
`LATEST` pointer.

## Categories and quota

| | easy (≤ 10 lines, 1 file) | mid (≤ 50 lines, not "≥ 3 files and ≥ 25 lines") | total |
|---|---|---|---|
| B1 scope, type inference, local optimizer rules | 4 | 8 | 12 |
| B2 expression API, error handling, boundary input | 3 | 5 | 8 |
| total | 7 | 13 | 20 |

All four cells are filled; there is no shortfall. Tier labels are size labels, not measured difficulty.

## Selection

1. Pool (`tasks/rounds/clean50_b_pool.py`, seed 20261117, output `clean50_b_pool.json` with every
   dropped PR and its reason). From 1123 merged 2026 PRs that change only `sqlglot/**.py` and
   `tests/**`: 204 hard and 21 over 150 lines dropped by size; 416 with `!`; 36 not fix/feat; 65
   that rewrite existing test lines; 32 with fewer than 3 added test lines; 5 referenced by a
   later commit; 29 members of a current or retired composite window; 12 existing single-PR tasks
   (the two authorised spares 8879 and 9043 are kept); 225 proposed for category A and left to
   thread A. **78 remain**: B1 easy 26, B1 mid 24, B2 easy 19, B2 mid 9.
2. Category is proposed by rule (source paths, title keywords) and decided per task by the
   reviewer from the main user-observable behaviour. Changing an optimizer file did not make a
   task B1 by itself, nor a parser file category A.
3. Order inside a cell: seeded shuffle, first-half-of-year PRs first (9 of the 20 selected tasks
   are from January–June). The first `ceil(1.75 × quota)` of each cell were shortlisted: 36.
4. Each shortlisted candidate was reviewed against the upstream issue and PR description
   (`validation/clean50_b/drafting_brief.md` is the exact instruction) and, unless the review had
   already excluded it, built and validated. Candidates were then taken in cell order until the
   quota was full (`tasks/rounds/clean50_b_finalize.py`). No model result was used anywhere.
5. Candidates whose hidden tests contain a single target assertion are ranked after all others of
   their cell. A replacement round for the two easy cells (10 more candidates in the same seeded
   order) was started to replace them and **stopped by the user before it finished**; its
   candidates are listed as not validated.

Shortlist outcome (`validation/clean50_b/candidates.json`, 46 entries with status and reason):
20 selected; 6 reserve (passed every check, quota already full: 7343, 7647, 7310, 7299, 8625,
8430); 12 excluded by review; 8 not validated (replacement round).

Excluded by review, with the reason class:

| PR | Reason |
|---|---|
| 7565, 8408, 7361, 7455, 8892 | main behaviour is category A (round-trip or transpile output); 9054 and 8920 of the replacement round likewise |
| 6873, 8173 | the only hidden assertion is the public example of the issue/PR, no further boundary |
| 7032 | no PR description and no issue; the single test pins a choice the title does not define |
| 8908 | pure performance fix; the added assertion already holds on the start state |
| 9070 | ten exact output strings are one arbitrary choice that the issue text contradicts |

## Tasks

| PR | cat | tier | fix date | behaviour | src lines / files | source | F2P | examples | notes |
|---|---|---|---|---|---|---|---|---|---|
| 7278 | B1 | easy | 2026-03-12 | alias resolution: same table joined unaliased and aliased | 4 / 1 | #7279 | 1 | 5/5 | single assertion |
| 7405 | B1 | easy | 2026-03-27 | simplify: negative literals as constants in range checks | 3 / 1 | PR text | 1 | 6/6 | audited |
| 7718 | B1 | easy | 2026-06-08 | name shadowing: unselected CTE vs struct column | 4 / 1 | PR text | 1 | 5/5 | single assertion |
| 7791 | B1 | easy | 2026-06-24 | simplify: non-commutative subtraction in comparisons | 10 / 1 | PR text | 1 | 6/6 | |
| 7281 | B1 | mid | 2026-03-24 | type propagation to ORDER BY alias references | 37 / 1 | PR text | 1 | 6/6 | |
| 7656 | B1 | mid | 2026-05-21 | type inference for aggregate / ordered-set functions | 17 / 4 | PR text | 1 | 6/6 | |
| 7686 | B1 | mid | 2026-05-28 | projection pruning keeps set-returning projections | 12 / 1 | PR text | 1 | 5/5 | |
| 8025 | B1 | mid | 2026-08-04 | GROUP BY ordinals under projection pruning | 43 / 1 | PR text | 2 | 5/5 | |
| 8247 | B1 | mid | 2026-08-24 | qualified star exclusion scoped to its source | 16 / 1 | #8245 | 1 | 5/5 | |
| 8324 | B1 | mid | 2026-09-10 | simplify: month-based intervals across a comparison | 23 / 1 | PR text | 1 | 6/6 | |
| 8467 | B1 | mid | 2026-09-30 | struct field path vs colliding source alias | 26 / 1 | PR text | 1 | 5/5 | |
| 9043 | B1 | mid | 2026-11-13 | SEMI/ANTI join alias visibility in ON clauses | 50 / 2 | #9037 | 3 | 6/6 | audited; spare |
| 7665 | B2 | easy | 2026-05-21 | exception type on truncated JSON path input | 3 / 1 | PR text | 1 | 4/4 | single assertion |
| 7737 | B2 | easy | 2026-06-11 | unbounded recursion replaced by the ordinary error | 10 / 1 | #7732 | 1 | 6/6 | single assertion |
| 8879 | B2 | easy | 2026-11-02 | `is_int` on unconvertible number literals | 8 / 1 | #8878 | 4 | 5/5 | audited; spare |
| 7955 | B2 | mid | 2026-07-27 | executor: multiplicity of INTERSECT/EXCEPT ALL | 18 / 1 | #7954 | 1 | 6/6 | audited |
| 8144 | B2 | mid | 2026-08-12 | executor: unsupported operator (ILIKE) | 13 / 1 | PR text | 1 | 6/6 | |
| 8158 | B2 | mid | 2026-08-13 | executor: NULL ordering, TypeError on NULL | 11 / 1 | PR text | 1 | 6/6 | |
| 8219 | B2 | mid | 2026-08-19 | executor: OFFSET ignored, LIMIT after HAVING | 21 / 2 | PR text | 2 | 6/6 | |
| 8221 | B2 | mid | 2026-08-20 | executor: IN / ANY subquery without FROM | 8 / 3 | PR text | 1 | 6/6 | |

Manifest with ids, SHAs, images, sources and validation fields: `tasks/rounds/clean50_b.json`;
id list: `tasks/rounds/clean50_b.txt`.

Spares: 8879 and 9043 had instances validated with one base run under an older grader. Both were
rebuilt here under grader 1.4 with 2 + 2 runs and got prompts; they are 2 of the 20.

## Prompts

English, drafted by AI assistants (four parallel reviewers, one PR list each) from the upstream
issue and PR description, read through a web fetch tool. **The tool returns summaries, not
verbatim page text**; `validation/clean50_b/sources/pr<N>.md` records the URLs and a paraphrase.
6 tasks have a linked issue, 14 rest on the PR description. Hidden tests were used to check that
the prompt determines each assertion (`assertion_map` in `validation/clean50_b/notes/pr<N>.json`),
not as the source of the wording. **No human has reviewed the prompts.**

An automatic check found no diff text and no path of a reference-patch file in any prompt.

## Validation (all 20)

- Build: `python3 tasks/build_task.py --repo-dir .cache/sqlglot --pr <N> --runs 2 --base-runs 2 --workers 2`,
  two builds at a time (the machine had no other Docker load; thread A was not running on it).
  Every task: both base runs fail, both reference runs pass completely, no test with differing
  results, no `reference_not_passing` entry, hence no collection error and no import-induced
  FAIL_TO_PASS. Logs: `logs/clean50_b/build/`; raw per-run results: `hidden/<id>/validation/`.
- Prompt examples: executed in the task image on the start state and with the reference
  (`hidden/<id>/prompt_examples_check.json`); bug examples fail on the start state and hold with
  the reference, `holds_on_base` examples hold in both. 111 examples in total.
- Acceptance pass after the selection was frozen (`tasks/rounds/clean50_b_accept.py`,
  `validation/clean50_b/acceptance.json`): 20 of 20. It re-ran the examples, re-checked the hidden
  material against the upstream clone and the image leak check (one commit, clean tree, no pip
  copy of sqlglot; hidden tests and the reference patch are not in the image), and ran the cheap
  grader cases: empty, whitespace-only, test-only, non-diff and out-of-scope patches are never
  resolved (8/8 per task, `validation/clean50_b/selfcheck_quick/`).
- Full grader self-check for version 1.4, once, on `sqlglot__pr8879`: started but **not finished** (stopped so the batch could be pushed); the 17 cases completed before the stop all matched their expectation
  (`logs/clean50_b/selfcheck_pr8879.log`, `validation/clean50_b/selfcheck/`).

## Coverage audit (4 tasks, one per category × tier)

For each, an incomplete patch that a model could plausibly submit and a correct patch that
differs from the reference were written and graded with the real grader
(`validation/clean50_b/audit/<id>/`: patches, edit scripts, grader output, `result.json`).

| Task | Incomplete patch | Prompt bug examples it passes | Grader | Alternative correct patch | Grader |
|---|---|---|---|---|---|
| 7405 (B1 easy) | handles a negative constant only on the right-hand side | 2/5 | `functional_fail`, 0/1 | separate signed-number check used in two places, the reference's function untouched | `resolved` |
| 9043 (B1 mid) | always binds the join alias, misses the struct-column fallback | 4/4 | `functional_fail`, 2/3 | separate pre-pass over SEMI/ANTI joins | `resolved` |
| 8879 (B2 easy) | handles only oversized exponents, not malformed text | 3/4 | `functional_fail`, 3/4 | decides from the literal text, no conversion attempt | `resolved` |
| 7955 (B2 mid) | counters keyed by left rows only, crashes on a right-only row | 4/4 | `functional_fail`, 0/1 | tags rows with their occurrence number | `resolved` |

All four incomplete patches were rejected and all four alternatives accepted at the first
attempt. Findings recorded by the auditors:

- 7955: the row-order rule stated in the prompt is barely pinned by the hidden test; an order-insensitive
  implementation of `EXCEPT ALL` would probably still pass. Not confirmed by a graded patch.
- 7405 and 7955 have one FAIL_TO_PASS test each, so the score is all-or-nothing; for 7405 no wrong
  patch could be constructed that passes every prompt example and still fails the hidden fixture.
- 8879: the malformed-literal rule is pinned by one hidden assertion.
- 9043: two rules (alias visible only in its own ON clause; alias lists) were not probed by an
  incomplete patch.

## Known weak points

- **Four easy tasks have a single target assertion** in their hidden tests (7278, 7718, 7665,
  7737). The prompt shows different inputs, so the hidden case is unseen, but there is no further
  undisclosed boundary. This does not meet the "meaningful undisclosed boundary" criterion
  strictly. They are in the set because the replacement round was stopped; `single_hidden_assertion`
  marks them in the manifest. Three reserves have the same property (7343, 7647, 7310).
- 17 of the 20 tasks have one FAIL_TO_PASS test (several are fixture-driven tests with many
  input/output pairs); the partial score carries little information, use `resolved`.
- 14 prompts rest on the PR description only; for 8219 the PR cross-references issues in the
  author's fork that were not read.
- Assertions that already hold on the start state exist in some hidden tests (noted per task);
  they add nothing to discrimination but are harmless.
- 8025's prompt names the public `journal` argument and `sqlglot.optimizer.journal.revert`, which
  exist on the start state; 8467 compares one tree shape that qualification already produces
  without the alias collision. Both are stated in the prompts and recorded under `risks`.
- Five executor tasks (7955, 8144, 8158, 8219, 8221) are from the same three weeks and the same
  module; they are separate PRs but one topic area. B2 mid had only 9 candidates in the pool.
- Not done: a second-solution or incomplete-patch check for the other 16 tasks; duplicate check
  against thread A; any model run.

## Reproduce

```bash
python3 tasks/list_candidates.py --repo-dir .cache/sqlglot > logs/clean50_b/candidates_2026.jsonl
```
```bash
python3 tasks/rounds/clean50_b_pool.py --repo-dir .cache/sqlglot --candidates logs/clean50_b/candidates_2026.jsonl
```
```bash
python3 tasks/build_task.py --repo-dir .cache/sqlglot --pr 7405 --runs 2 --base-runs 2 --workers 2
```
```bash
python3 tasks/verify_prompt_examples.py --instance-id sqlglot__pr7405
```
```bash
python3 tasks/rounds/clean50_b_accept.py
```
`tasks/rounds/clean50_b_finalize.py` re-derives the selection, but only while the artifacts of the
non-selected candidates still exist; they were removed from `hidden/`, `tasks/instances/` and
`tasks/prompts/` after selection (draft prompts are in `validation/clean50_b/drafts/`), so the
frozen record is `validation/clean50_b/candidates.json`.
