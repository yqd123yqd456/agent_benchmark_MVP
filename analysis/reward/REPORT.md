# Reward design: what the stored results say

Offline analysis of the 300 final benchmark records (100 tasks x GPT-5.4 mini, GPT-6 Luna, Claude
Haiku 5.5) and of the 77 task x model pairs that were run twice (findings 1 to 4), followed by a
multi-rollout experiment run for this question (findings 5 to 7). Findings 1 to 4 use stored results
only; every number is recomputed from the stored grader output by
`python analysis/reward/analyze.py` (tables: `out/tables.md`, per record: `out/rewards_per_record.csv`).

It answers a narrow question: **for a fixed policy, how sparse is each reward and does it
distinguish outcomes?** It says nothing about whether training on any of these rewards improves a
policy; no policy was trained.

## Rewards compared

All are terminal rewards computed from the independent grader's observation (`rlenv/rewards.py`).

| Reward | Definition |
|---|---|
| `binary` | 1 if every target test passes and nothing regresses, else 0 |
| `partial` | share of target tests passing; regressions ignored |
| `regression_aware` | `partial` - 1 if anything regressed (can be negative) |
| `graded_score` | `partial`, but 0 if anything regressed (the benchmark's `score` column) |
| `requirement` | composite tasks only: share of sub-requirements whose detecting tests all pass |

Note on the existing data: the `score` column of `per_task.csv` is `graded_score`, not `partial`.
Counts of "runs with a partial score" taken from that column already exclude regressing patches.

## Findings

### 1. Finer rewards add signal almost only where the verifier has several target tests

![positive coverage](out/positive_coverage.png)

Runs with a positive reward, GPT-5.4 mini (the only model far from the ceiling):

| Task tier | Runs | `binary` | `graded_score` | `partial` | `requirement` |
|---|---|---|---|---|---|
| normal (easy/mid single PR) | 43 | 24 | 26 | 29 | - |
| hard single PR | 43 | 7 | 11 | 14 | - |
| composite (3-8 PRs) | 14 | 1 | 7 | 9 | 8 |

On composite tasks the share of runs with a positive reward goes from 1/14 under `binary` to 7/14
under `graded_score`. On normal tasks it goes from 24/43 to 26/43.

The reason is mostly mechanical. 58 of the 86 single-PR tasks have exactly one target test, so
`partial` and `binary` are the same function there (32 of 43 normal, 26 of 43 hard). Every
composite task has 4 to 13 target tests. The data therefore show that reward granularity follows
**verifier granularity**; they do not show that it follows task complexity as such. One hard task
(`sqlglot__pr8026`) has 85 target tests that pass or fail together and carries no partial signal.

### 2. A reward that ignores regressions pays in full for patches that break existing behaviour

26 of the 300 runs regress something. In 14 of them at least one target test passes, so `partial`
and `graded_score` differ. In 9 of them **all** target tests pass, so `partial` pays 1.0 for a
patch that is not a correct solution:

- GPT-5.4 mini: `pr7394`, `pr7281`, `pr8007`, `pr6671`, `pr8574`
- GPT-6 Luna: `w8667_8674`, `w9020_9024`, `pr7630`
- Claude Haiku 5.5: `w8667_8674`

Under `partial`, 37 mini runs get the maximum reward although only 32 are resolved. This is the
concrete risk of moving from an outcome reward to a partial one: "make the target tests pass" is
rewarded even when it is achieved by changing behaviour the task did not ask to change.
`regression_aware` and `graded_score` remove it; they differ only in whether a regressing patch is
scored 0 or negative (15 mini runs are negative under `regression_aware`).

No final record tried to modify files outside the allowed paths (tests, configuration), so the
grader's path guard was not exercised by these three models in the final runs.

### 3. Share of tests and share of sub-requirements disagree, and the map is coarser than it looks

For the 14 composite tasks the coverage audit maps each member PR to the target tests that fail
when that PR is left out: 70 sub-requirements have such tests, 5 do not and cannot enter the
`requirement` reward.

- In 11 of the 42 composite runs the two shares differ, by up to 0.32. Example: Luna on
  `w6650_6671` passes 3 of 4 target tests (0.75) but completes 3 of 7 sub-requirements (0.43);
  GPT-5.4 mini on `w8208_8202` passes 1 of 5 tests (0.20) but completes 2 of 4 sub-requirements (0.50).
- The second example shows the limit: in 6 of the 14 tasks one test method is the detecting test of
  several sub-requirements, so those sub-requirements can only be credited together.
- `requirement` as defined here ignores regressions. Luna and Haiku both get 1.0 on `w8667_8674`
  while breaking an existing test. A usable version needs the same regression rule as `graded_score`.

Only 18 composite runs are unresolved with a test run, 11 of them from one model. This is enough to
show that the two definitions rank patches differently, not to say which ranking is better.

### 4. Repeated runs: little within-group variance, and none of it comes from a finer reward

![repeat variance](out/repeat_variance.png)

77 task x model pairs have two eligible runs (67 normal, 10 hard, **no composite**; 15 mini, 30
Luna, 32 Haiku). A group whose runs get the same reward gives no relative signal.

| Model | Groups | Zero variance under `binary` | of which both 0 | of which both 1 | Zero variance under `graded_score` |
|---|---|---|---|---|---|
| GPT-5.4 mini | 15 | 12 | 6 | 6 | 12 |
| GPT-6 Luna | 30 | 29 | 2 | 27 | 29 |
| Claude Haiku 5.5 | 32 | 30 | 0 | 30 | 30 |

- 71 of 77 groups have no variance under `binary`. For Luna and Haiku the cause is saturation (both
  runs resolved); for mini half of the constant groups are "both failed".
- No group gains variance from `graded_score`. One mini group (`pr7394`) gains variance under
  `partial`, and only because one of its two runs passed the target test while regressing.
- Two runs per group, different batches and machines, and no composite task: this is why the
  multi-rollout experiment below was run.

## Multi-rollout experiment: 8 rollouts per composite task

Round `r6_rollouts_gha_20261229_054939`: the 14 composite tasks x 8 independent rollouts of GPT-5.4
mini = 112 runs, every episode run through `rlenv.SQLGlotEnv` (prompt, limits and grader of the
composite pilot). All 112 runs have a valid grader result; there was no infrastructure failure and
no budget stop. Estimated API cost $17.62. The environment wrote 112 episode files (3,830 steps, all
valid). Numbers below come from `python analysis/reward/rollouts.py` (`out/rollouts.md`, per run:
`out/rollouts_per_run.csv`).

![within-task spread](out/rollout_groups.png)

A group is the 8 rollouts of one task. A group in which all 8 rewards are equal gives a
group-relative method (GRPO and similar) nothing to rank.

| Reward | Groups with variance (of 14) | Mean within-group std | Runs with reward > 0 (of 112) | Cost per group with variance |
|---|---|---|---|---|
| `binary` | 0 | 0 | 0 | - |
| `graded_score` | 11 | 0.085 | 24 | $1.60 |
| `requirement`, 0 on regression | 9 | 0.103 | 22 | $1.96 |
| `partial` | 13 | 0.131 | 57 | $1.36 |
| `regression_aware` | 14 | 0.439 | 24 (55 negative) | $1.26 |

### 5. Under the outcome reward the whole experiment carries no signal

No rollout resolved its task (0 of 112), so `binary` is 0 everywhere and all 14 groups are constant.
For this policy on these tasks, an outcome-only reward would have spent the full budget without one
informative group. `graded_score` gives variance in 11 of 14 groups from the same runs.

### 6. Most of the extra signal in `partial` comes from patches that break something

56 of the 112 runs regress existing behaviour. `partial` is positive in 57 runs, `graded_score` in 24:
the 33 runs in between pass some target tests while breaking others. One run (`w6987_6991`, rollout 3)
passes all 4 target tests and regresses; `partial` pays it 1.0. The two groups that `partial` has and
`graded_score` lacks (`w6650_6671`, `w8667_8674`) consist only of regressing or empty patches.

`regression_aware` has variance in every group, but its spread is mostly the penalty: it separates
regressing from non-regressing runs by a full point and target-test progress by fractions. Whether
that is the ranking one wants depends on how the penalty is weighted against progress; this
experiment does not settle it.

### 7. The signal that is there is coarse

Under `graded_score` a group has 2.1 distinct reward values on average and 3 groups have one. The
largest spread is on `w6728_6679` (0 to 0.8). Three groups have no variance under `graded_score`:
`w6807_6814` (no target test passed in any rollout), `w6650_6671` and `w8667_8674`.

16 of the 112 runs end with an empty patch after repeated output-format errors, not after an attempt
at the task. They count as reward 0 like any other failure; a training setup would want to treat
them separately.

### Comparison with the earlier single run

The earlier single run per task (composite pilot, six weeks before) resolved 1 of these 14 tasks and
had a mean `graded_score` of 0.185; the 112 rollouts resolve none and average 0.068. Per task, the
earlier result lies within the range of the 8 rollouts except for `w6728_6679` (5 of 5 earlier, at
most 4 of 5 now).
The two rounds differ in date and in execution path (the earlier one ran the harness directly, this
one through the environment), and no control ran the old path on the same day. Run-to-run variance,
a change on the provider's side and the execution path cannot be separated from these data. The
path itself is checked for equal commands, patches and per-test results on scripted and replayed
runs (`rlenv/README.md`).

## Limits

- One run per task and model in the 300 final records; 6 of the 77 repeated pairs flipped between
  resolved and not resolved, so single cells are within run-to-run noise.
- 14 composite tasks, of which GPT-5.4 mini resolves 1. Every composite statement rests on at most
  14 runs per model.
- Target tests are test methods. One method can hold many assertions, so "1 of 1" hides partial
  progress inside the method.
- All tasks were seen during development; there is no held-out split.
- The multi-rollout round covers one model and the 14 composite tasks only: 8 rollouts per group, no
  single-PR task, no second model.
- Sparsity and variance of a reward under a fixed policy are properties of the signal. Whether a
  denser signal is a better training signal is not tested here; no policy was trained.
