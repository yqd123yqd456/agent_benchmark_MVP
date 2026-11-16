# r4c_gha_20261116: 14 composite tasks x mini54 / Luna / Haiku on GitHub Actions

First real-model pilot of the composite (multi-PR) development tasks. 14 tasks, one run per model
and task: this is far too little to estimate a resolve rate for a final task set, and it shows
nothing about the run-to-run variation of a model. These are development tasks.

- Workflow run 43799919407, code ac8d19fdb4db9fd84a399f65024c01df9d8f9f3e, one dispatch (d1), no rerun.
- Manifest `tasks/rounds/r4_composite_actions.json`; assignment `assignment.json` (14 shards, 1 task each).
- Grader 1.4, runtime protocol v2, mini-swe-agent 2.4.6. Step limit 150, agent wall time 2400 s,
  180 s per command, 900 s grading timeout, 4 pytest workers (4 CPUs, 6 GiB) for grading.
- Models as served: `gpt-5.4-mini-2026-03-17`, `gpt-6-luna`, `claude-haiku-5-5`.
- Full tables: `summary.md` / `summary.json`. No-API self-check before the launch: run 43799384173.

## Result

42/42 runs have a valid model score; no infrastructure failure, no budget stop, no retry of a run.
Resolved: mini54 1/14, Luna 8/14, Haiku 13/14.

No run ended because of the step limit or the wall-time limit (most calls in one run: 84 of 150;
longest agent time: 794 s of 2400 s). One run ended with `RepeatedFormatError` (mini54 on
`w7792_7794`, graded `empty_patch`).

## First-pass attribution of the 20 failures (not reviewed by a human)

Based on the failing tests, the grader records and the prompts; the trajectories were not read.

| Run | Category | First-pass attribution |
|---|---|---|
| `w8667_8674` Haiku, Luna | regression (12/12 targets, 1 regression) | **Possible prompt ambiguity.** Both models fail the same existing test, `TestDialect::test_array`: they emit the new `IF(COUNT(*) = 0, NULL, COALESCE(ARRAY_AGG(DISTINCT x IGNORE NULLS ...), []))` form where the test still expects `ARRAY_AGG(DISTINCT x ORDER BY x)`. Part (b) of the prompt describes the new form for DuckDB input; how far it applies is not stated explicitly. The test file is in the task image, so a model could have run it. |
| `w6650_6671` Luna | functional_fail (3/4) | Model changed behaviour the prompt did not ask for: `TO_TIMESTAMP(123.4)` no longer parses as an unparsed function. The test asserts the internal class `exp.Anonymous`; part 7 says "numeric (epoch)" without excluding decimals. Review the wording. The unverified part 2 (`UNIFORM`) is not involved. |
| `w8778_8788` Luna | functional_fail (12/13) | Model error: the Postgres example `INTERVAL '1''; SELECT 1; --' DAY TO SECOND` is quoted in the prompt and loses its unit. |
| `w8874_8859` Luna | fail_and_regression (4/5, 1 regression) | Model error: its own Oracle change raises `Unexpected keyword: 'nlsparam'`; it also breaks a Snowflake `VALUES` test. |
| `w8795_8694` Luna | fail_and_regression (4/7, 2 regressions) | Model error in the type-annotation and subquery-unnesting parts. The unverified part 1 (quoted variable names) passes. |
| `w9020_9024` Luna | regression (7/7, 1 regression) | Model error: breaks Redshift `CONVERT(INT, x)`. |
| `w7792_7794` mini54 | empty_patch, `RepeatedFormatError` | Submission-format failure after 71 calls (15 API retries in this run). |
| `w6768_6761` mini54 | eval_timeout | The patch makes most of the suite fail slowly; the test run was stopped at 900 s at about 97 %. Per-test results are therefore not available. Counted as a model failure by the grader. |
| the other 11 mini54 runs | functional_fail / fail_and_regression | Model error: short runs (50-125 s, 13-33 calls) that implement only some parts; 0-5 of 4-13 target tests pass, several with many regressions. |

### The five sub-requirements without omission evidence (audit)

| Requirement | What this pilot shows |
|---|---|
| `w6768_6761` part 1 | Luna and Haiku resolved; mini54 timed out in grading. No evidence either way about coverage. |
| `w6650_6671` part 2 | Haiku resolved; Luna's only failure is in part 7, not here; mini54 failed three target tests. |
| `w8679_8682` parts 1 and 3 | Luna and Haiku resolved; mini54 failed every target test, including the pivot and precedence tests. |
| `w8795_8694` part 1 | Haiku resolved; Luna passed the quoted-variable test and failed elsewhere; mini54 failed it. |

None of the 20 failures can be traced to one of these five requirements being under-tested, and
this pilot cannot show whether a patch omitting them would be accepted.

## Rate limits

OpenAI returned rate-limit errors 38 times (retried by the harness after 4-16 s; all runs went on):
19 retry lines in mini54 runs and 22 in Luna runs in total, which also include 3 content-policy
errors in two mini54 runs. Anthropic: none. At most 14 agents ran at the same time.

## Credential scan

No file matched an exact value of a key held by a job. The generic pattern scan matched twice, in
the trajectories of two Luna runs (`w6807_6814`, `w7792_7794`): one `sk-...`-shaped and one
`ghs_...`-shaped substring, each inside an `encrypted_content` field (an opaque base64 blob of
4-5 kB returned by the OpenAI API). They are chance matches in encrypted data, not credentials.
The matches were replaced by `[REDACTED-CREDENTIAL-PATTERN-<hash>]` in the stored trajectories
(recorded in each run's `job_meta.json`); nothing else in the evidence was changed. The same
cause most likely explains the two Luna runs that lost their evidence in `dev20_gha_20261116`.
