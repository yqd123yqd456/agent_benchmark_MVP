# r5_hardsingle_gha_20261116_044739: 23 hard single-PR tasks x Luna / Haiku / GPT-5.4 mini

23 filtered single-PR challenge tasks of round 5 (`tasks/rounds/r5_hardsingle.txt`), one run per
model and task (69 runs). These are filtered challenge tasks: they do not represent everyday
sqlglot PRs, and they are reported separately from the hand-picked development tasks and from the
composite tasks. Prompts were drafted by AI and have not been reviewed by a human. With one run per
model and task only counts can be reported; they do not support "model A is stronger than model B".

- Workflow run 43806205001, code b9d25ed6da4becee1d8ed947d9af82b20b6ebe41, one dispatch (d1), no rerun.
- No-API self-check before the launch: workflow run 43805483189 (passed).
- Manifest `tasks/rounds/r5_hardsingle_actions.json`: 23 shards, one task each; step limit 40, agent
  wall time 900 s, 180 s per command; budgets per run: Luna 0.10, Haiku 0.10, mini54 0.85 USD.
- Grader 1.4, runtime protocol v2, mini-swe-agent 2.4.6. Grading with 2 pytest workers (2 CPUs, 4 GiB).
- Models as served: `gpt-6-luna`, `claude-haiku-5-5`, `gpt-5.4-mini-2026-03-17`.
- Full tables: `summary.md` / `summary.json`; assignment: `assignment.json`.

## Result

69/69 runs have a valid model score. infra_error 0, budget_exceeded 0, not_run 0, no retry of a run.
The reference patch was resolved on every runner before the models ran.

| Model | Resolved | Cost estimate (USD) | API calls |
|---|---|---|---|
| Luna | 20/23 | 0.249 | 445 |
| Haiku | 23/23 | 0.306 | 353 |
| GPT-5.4 mini | 5/23 | 1.911 | 453 |

Cost is litellm's estimate from reported token usage (including each run's access check); it is not
an invoice. The most expensive mini54 run cost 0.151 USD (cap 0.85).

## Runs that ended with LimitsExceeded (1)

`sqlglot__pr8897` / Luna, 40 of 40 steps, graded `empty_patch`. **Not finished**: in its last steps
the model was still editing `sqlglot/parser.py` and its last test command had just shown a failure
it had introduced (`TestPostgres::test_create_tablespace`). It never created `patch.txt` and never
ran the submit command. This is not the "patch ready but not submitted" case.

## First-pass attribution of the 21 unresolved runs (not reviewed by a human)

From the failing assertions, the submitted patches' file lists and the prompts. No task was failed by
all three models (Haiku resolved all 23), so there is no "same assertion for all models" case.

| Run | Category | Attribution |
|---|---|---|
| 8202 Luna | functional_fail 2/3 | Model error. Raises `Positional reference $2 is out of range for source 'X'` for `SELECT x.$1, x.$2 FROM x AS x(alias_name)`; the prompt gives this exact case and its output. Drafter's risk applies: one all-or-nothing fixture test covers 14 cases. |
| 8202 mini54 | functional_fail 1/3 | Model error. Resolves `t.$2` although the column name occurs twice, and drops the quotes of `"HAS SPACE"`; both cases are given literally in the prompt. |
| 8674 Luna | functional_fail 3/4 | Model error. Breaks a behaviour the prompt lists as preserved: a percentile inside `PARTITION BY` of a window specification is no longer converted to `APPROX_QUANTILES(x, 2)[1]`. |
| 8674 mini54 | functional_fail 2/4 | Model error. The unsupported error for windowed percentiles is not raised and the distinct-array fold is not implemented. |
| 8897 Luna | empty_patch, LimitsExceeded | Not finished within 40 steps (see above). |
| 8897 mini54 | fail_and_regression 0/4, 38 regressions | Model error. Its parser change breaks ordinary `FROM table` parsing in many dialect tests. |
| 8682 mini54 | empty_patch, RepeatedFormatError | Submission-format failure after 35 calls; nothing was submitted. |
| 8524 mini54 | fail_and_regression 0/2 | Model error. Passes an argument `spark_slice` that its own expression class does not declare (`TypeError`). |
| 7187 mini54 | fail_and_regression 0/1 | Model error. Drops `IGNORE NULLS` in the round trip the prompt quotes; also stops raising an existing unsupported error. |
| 7188 mini54 | functional_fail 0/1 | Model error. Output unchanged; the `CASE WHEN` form quoted in the prompt is not produced. |
| 6814 mini54 | functional_fail 0/1 | Model error. New property class is not registered in the generator (`KeyError`). |
| 7584 mini54 | functional_fail 0/1 | Model error. Emits `DECIMAL(38, 5)(76, 38)`. |
| 8246 mini54 | functional_fail 1/3 | Model error. Column of the table function is not resolved; adds a column alias the expected output does not have. |
| 8694 mini54 | functional_fail 0/2 | Model error. Type annotation of struct/row values not implemented correctly. |
| 9075 mini54 | fail_and_regression 0/1 | Model error. Applies the Oracle `CASE WHEN COUNT(x) = 1 ...` form to Postgres and Snowflake output as well. |
| 7463 mini54 | functional_fail 0/1 | Model error. Emits `TABLE TABLE AS ...`. |
| 7457 mini54 | functional_fail 0/1 | Model error. Emits `ML.AI.FORECAST(TABLE MODEL AS ...)`. |
| 6671 mini54 | regression 1/1, 3 regressions | Model error on the risk the drafter named: the new form is also used for BigQuery/DuckDB input, which the prompt says must stay `MAKE_DATE`; one path raises `KeyError`. |
| 7141 mini54 | functional_fail 0/1 | Model error. Keeps `skip` in lower case; the prompt says upper case on output and quotes this example. |
| 8122 mini54 | functional_fail 0/1 | Model error. Passes an argument `label` that its expression class does not declare (`TypeError`). |
| 8574 mini54 | regression 2/2, 1 regression | Model error. Breaks Trino `WITH FUNCTION ... WITH RECURSIVE t(n) AS ...`. |

No failure shows evidence of an unclear prompt or of a grader/environment problem. For the tasks the
drafter flagged for review (8524, 8202, 6728, 6671, 8674, 7069, 7442): the failures on 8202, 8674,
6671 and 8524 are all against cases the prompt states explicitly; 6728, 7069 and 7442 were resolved
by all three models, which is consistent with the drafter's remark that they are template
reproduction or very easy.

## Not independent of the composite pilot

7 tasks share their PR with a round-4 composite task (8682, 6814, 8202, 8694, 6728, 6671, 8674).
Results on them and on the composite task that contains the PR are not independent samples and are
not pooled here.

## Operations

- 23 shards overlapped; at most 22 agents ran at the same time. First shard start to last shard end
  1101 s; workflow from dispatch to the end of the aggregate job 20 min 34 s.
- API retries logged: 2 OpenAI timeouts and 2 content-policy errors (all retried successfully); no
  rate-limit error in this run.
- Credential scan: no exact key value in any file. One generic `sk-...`-shaped match inside a Luna
  trajectory (`sqlglot__pr6814`) was replaced by a marker and recorded in that run's `job_meta.json`;
  in the previous round such matches were chance substrings of OpenAI `encrypted_content` blobs.
