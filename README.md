# SQLGlot RL environment and coding-agent benchmark

A reinforcement-learning environment and benchmark for coding agents, built from 100 real, merged
pull requests of [tobymao/sqlglot](https://github.com/tobymao/sqlglot). An episode gives the agent a
repository snapshot and an issue-style request in a network-isolated Docker container; the agent
acts with shell commands; a hidden test suite in a fresh container verifies the final patch and
produces the reward.

The same tasks, containers and verifier serve two uses:

- **RL environment** ([`rlenv/`](rlenv/README.md)): `reset` / `step` / `evaluate`, five configurable
  rewards, JSONL trajectories, a frozen training / held-out split and task sampling.
- **Benchmark**: one run per task for three models with strict resolution, run with
  [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) locally or as a sharded GitHub
  Actions matrix.

## Environment

```python
from rlenv.env import SQLGlotEnv

env = SQLGlotEnv(reward_type="graded_score", max_steps=40, seed=0)
obs, info = env.reset(task_id="sqlglot__pr9088")        # or env.reset(tier="composite")
while True:
    action = policy(obs["text"])                         # one shell command
    obs, reward, terminated, truncated, info = env.step(action)
    if terminated or truncated:
        break
env.export_trajectory("episode.jsonl")
env.close()
```

| Element | Definition |
|---|---|
| Task set | 100 tasks: 43 normal and 43 hard single-PR changes, 14 composites of 3–8 consecutive PRs |
| Initial state | Source snapshot of the PR's parent commit in `/testbed`, as a one-commit git repository; fresh container per episode |
| Observation | Task text at `reset`; output and return code of each command |
| Action | One shell command, 180 s deadline; no network, 1 CPU / 3 GB |
| Termination | `terminated`: the agent submits and the patch is graded. `truncated`: step or wall-time limit, reward 0 |
| Reward | Terminal, computed from the verifier's per-test result; all five rewards are returned in `info["rewards"]`, so an episode can be relabelled without re-grading |
| Trajectory | One JSONL file per episode (`reset`, `step`…, `outcome`); the 439 stored benchmark runs convert to the same format |

`evaluate(patch)` grades a patch without an episode. `rlenv/harness_env.yaml` routes mini-swe-agent
through the environment, so real model rollouts and the benchmark use one code path.

## Verifier

The reward is only as good as the verifier, so most of the checking effort went here.

- **How it grades.** Fresh container without network; only changes under `sqlglot/` are kept;
  hidden post-change tests replace `tests/`; the full suite runs. The result lists every
  FAIL_TO_PASS and PASS_TO_PASS test, so regressions are visible to the reward.
- **Hidden material.** Tests and the reference patch live under `hidden/<id>/` and are never copied
  into the agent's container. The image has one commit, no upstream history and no installed sqlglot.
- **Self-check.** Every task can be checked with 21 patches of known outcome (empty patch, test
  tampering, an embedded `conftest.py` that forces tests green, regression, missing fix, timeout, …).
  An early version of this check found and fixed a false accept. On a 7-task sample rebuilt from
  scratch on Linux, 147 of 147 cases matched ([VERIFY.md](submission/VERIFY.md)).
- **Validation per task.** The start state must fail the target tests and the reference patch must
  pass the whole suite.
- **Omission audit for composites.** For 70 of 75 sub-requirements, a patch that leaves that part
  out is rejected by the hidden tests ([audit](docs/r4_composite_audit.md)). This audit is also the
  requirement map behind the `requirement` reward.
- **Infrastructure errors are not outcomes.** A grading failure that is not the agent's gives
  `reward = None`, never 0.

## Reward design

| Reward | Definition |
|---|---|
| `binary` | 1 if every target test passes and nothing regresses, else 0 |
| `partial` | share of target tests passing; regressions ignored |
| `regression_aware` | `partial` − λ if anything regressed (can be negative) |
| `graded_score` | `partial`, but 0 if anything regressed (default) |
| `requirement` | composites only: share of sub-requirements whose detecting tests all pass |

What the 300 stored benchmark runs say about these rewards
([analysis](analysis/reward/REPORT.md), recomputed offline by `python analysis/reward/analyze.py`):

- **Density follows verifier granularity.** For gpt-5.4-mini on composites, runs with a positive
  reward go from 1 of 14 under `binary` to 7 of 14 under `graded_score`. On normal tasks the gain is
  24 to 26 of 43, because 58 of the 86 single-PR tasks have exactly one target test and every
  reward is the same function there.
- **Ignoring regressions rewards wrong patches.** 26 of 300 runs break existing behaviour; in 9 of
  them all target tests pass, so `partial` pays 1.0 for a patch that is not a solution.
  `graded_score` and `regression_aware` remove this.
- **Test share and requirement share rank patches differently** in 11 of 42 composite runs, by up
  to 0.32. In 6 of 14 composites one test detects several sub-requirements, which limits how fine
  the `requirement` reward can be.
- **Stored repeats carry little relative signal.** 71 of 77 task × model pairs that were run twice
  get the same `binary` reward both times, mostly from saturation of the stronger models.

**Multi-rollout experiment.** 8 rollouts of gpt-5.4-mini on each of the 14 composites, run through
the environment (112 runs, all graded, about $18 of API cost). A group is the 8 rollouts of one
task; a group whose rewards are all equal gives a group-relative method such as GRPO nothing to rank.

| Reward | Groups with variance (of 14) | Mean within-group std | Runs with reward > 0 (of 112) |
|---|---:|---:|---:|
| `binary` | 0 | 0 | 0 |
| `graded_score` | 11 | 0.085 | 24 |
| `partial` | 13 | 0.131 | 57 |

No rollout resolved its task, so the outcome reward carries no signal in any group, while
`graded_score` separates rollouts in 11 of 14 from the same runs. Of the 57 runs that `partial`
rewards, 33 break existing behaviour. The signal is coarse: about two distinct reward values per
group.

![within-task reward spread](analysis/reward/out/rollout_groups.png)

These analyses describe the reward signal under fixed policies. No policy was trained.

## Split and sampling

[`rlenv/splits/policy_split_v1.json`](rlenv/splits/policy_split_v1.json) freezes 69 training and 31
held-out tasks, stratified by tier (30 / 30 / 9 and 13 / 13 / 5). Tasks that share an upstream PR
stay on the same side, so a composite and a single-PR task made from one of its members are never
split. `sample_task` draws uniformly, stratified by tier, or weighted by p(1−p) of the recorded
solve rate; the weighted mode uses training-split statistics only.

## Environment checks

`.github/workflows/rlenv-check.yml` runs on every push that touches the environment:

- **Parity with the benchmark harness** on `sqlglot__pr9088`: the harness's scripted agent, the same
  commands through `SQLGlotEnv`, and the harness routed through `SQLGlotEnv` give the same patch,
  per-test results, score and observations.
- **Replay of stored model runs**, one per tier: the stored commands reproduce the stored patch and
  per-test results.
- **Four environments in parallel**: no episode sees another's files, and `reset` / `close` leave no
  container behind.
- 22 offline unit tests for rewards, trajectories, split and sampling.

## Benchmark results

One run per task and model, strict resolution (all target tests pass, no regression), grader 1.4.

| Group | Tasks | gpt-5.4-mini | gpt-6-luna | claude-haiku-5-5 |
|---|---:|---:|---:|---:|
| Normal (easy and mid single-PR changes) | 43 | 55.8% | 93.0% | 95.3% |
| Hard single-PR changes | 43 | 16.3% | 76.7% | 93.0% |
| Composites (3–8 consecutive PRs in one request) | 14 | 7.1% | 57.1% | 92.9% |
| **All** | **100** | **32%** | **81%** | **94%** |

All 300 task × model outcomes are recorded, with no infrastructure error. The set separates the
three configurations but is close to saturated for the strongest one; see
[the report](submission/REPORT.md).

Per-task results: [`submission/results/per_task.csv`](submission/results/per_task.csv). Tables:
[`submission/results/summary.md`](submission/results/summary.md). Task list:
[`submission/tasks/manifest.md`](submission/tasks/manifest.md).

## Quick start

Requirements: Linux x86_64 or WSL2, Docker, Python ≥ 3.10, git.

```bash
pip install -r requirements-host.lock.txt
```

Check the environment's rewards, trajectories, split and sampling (no Docker, no API key):

```bash
python -m unittest rlenv.tests.test_rewards rlenv.tests.test_offline
```

Rebuild the result tables from the committed raw results (no Docker, no API key):

```bash
python submission/scripts/collect_records.py
```
```bash
python submission/scripts/summarize_results.py
```

Rebuild one task from scratch, validate it and self-check the grader (Docker, about 15 minutes):

```bash
scripts/reproduce_one.sh 8762 local
```

Run one model on one task (set the provider key in your shell first):

```bash
python bench/round.py --run-id demo --instances sqlglot__pr8762 --condition haiku=anthropic/claude-haiku-5-5 --step-limit 40 --wall-time 900 --provider-budget 0.5
```

The full procedure, from mining candidate PRs to the tables, is in
[submission/PROCEDURE.md](submission/PROCEDURE.md).

## Layout

| Path | Content |
|---|---|
| `environment/` | Dockerfiles and pinned dependencies |
| `tasks/` | Candidate mining, task build and validation, prompts, instances, selection records |
| `hidden/<id>/` | Hidden tests, reference patch, test lists, validation runs |
| `eval/` | Grader, grader self-check, unit tests |
| `rlenv/` | RL environment: episode API, rewards, trajectories, split, sampling, harness adapter |
| `analysis/reward/` | Reward analysis (stored runs and multi-rollout experiment) and its report |
| `bench/` | mini-swe-agent configuration, round runner, command supervisor, monitor |
| `scripts/`, `.github/workflows/` | Image builds, round launchers, sharded GitHub Actions matrix and aggregation |
| `runs/`, `results/`, `logs/` | Raw evidence: trajectories, patches, per-test results, logs |
| `submission/` | Report, procedure, manifest, result tables and the scripts that generate them |
| `docs/` | Design notes, audits and development logs (some in Chinese) |

## Next steps

- **More rollout groups.** The multi-rollout experiment covers one model and the 14 composites.
  Next: the 28 single-PR tasks with two or more target tests, and a second policy.
- **Trainer integration.** The environment has not been connected to a training loop; no policy
  update has been run on it.
- **Throughput.** Grading takes 20–110 s per episode and parallelism is checked with four
  environments; training scale needs vectorised environments and a faster verifier path.
- **Denser rewards.** Rewards are terminal only. Candidates: per-step shaping, and a
  regression-aware `requirement` reward.
- **Verifier granularity.** 58 single-PR tasks have one target test; splitting target tests would
  give partial rewards something to measure there.
- **Reward-hacking probes.** Adversarial patches written against each reward function, beyond the
  grader self-check.
- **Wider parity.** Environment parity is checked on four tasks; extend to all 100.
- **Unseen evaluation tasks.** All 100 tasks were used during development, each task × model was
  run once, and the tasks come from public pull requests; the held-out split is held out from
  policy training only. New tasks from later PRs would give a clean test set.
- **Harbor export** of the tasks, verifier and rewards.

More detail: [benchmark report](submission/REPORT.md), [known gaps](REMAINING.md),
[environment limits](rlenv/README.md).

## AI assistance

Most code, prompts, audits and documents were produced with AI coding assistants (Claude Code and
Codex) under the author's direction. Development logs are in `docs/conversation_logs/`. Model
trajectories under `runs/` are benchmark data, not development logs.

## License

Code and documentation in this repository are released under the [MIT License](LICENSE). Task
material derived from sqlglot (source snapshots referenced by commit, test files, reference
patches) remains under sqlglot's MIT License; see [NOTICE](NOTICE).
