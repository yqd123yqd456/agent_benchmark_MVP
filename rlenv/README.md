# rlenv: the benchmark tasks as a reset/step environment

A thin layer over the existing benchmark: same task images, same container limits, same command
supervisor, same grader. It adds an episode interface, configurable terminal rewards and one
trajectory format. Nothing in `eval/`, `bench/`, `hidden/`, `tasks/` or `submission/` is changed.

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

| Call | What it does |
|---|---|
| `reset(task_id=None, tier=None)` | starts a fresh, network-less container from the task image; returns the task text |
| `step(action)` | runs one shell command (180 s deadline); returns `obs, reward, terminated, truncated, info` |
| `evaluate(patch, task_id=None)` | grades a patch with the benchmark grader in a fresh container; returns `(reward, info)` |
| `sample_task(tier, kind, split=, mode=)` | seeded draw; `split`: `train` / `held_out`; `mode`: `uniform`, `stratified`, `difficulty` (experimental) |
| `export_trajectory(path)` | writes the episode as JSONL |
| `close()` | removes the container |

**Episode end.** `terminated`: the agent ran the submission command (`info["submit_command"]`) and the
patch was graded. `truncated`: the step or wall-time limit was reached; nothing is graded and the
reward is 0, as in the benchmark harness. Rewards are terminal; every other step returns 0.

**Rewards** (`rlenv/rewards.py`): `binary`, `partial`, `regression_aware`, `graded_score`,
`requirement` (composite tasks only). `info["rewards"]` always carries all of them, so an episode
can be relabelled without re-grading. Grading problems that are not the agent's (infrastructure
errors) give `reward = None`.

**Trajectories** (`rlenv/trajectory.py`): one JSONL file per episode (`reset` line, one `step` line
per command, `outcome` line). Stored benchmark runs convert to the same format:

```bash
python -m rlenv.trajectory --out trajectories          # the 300 final records
python -m rlenv.trajectory --out trajectories --all    # all 439 stored records
```

## Training / held-out split and sampling

`rlenv/splits/policy_split_v1.json` (rule and seed in `rlenv/split.py`) freezes 69 training and 31
held-out tasks, stratified by tier. Tasks that share an upstream PR are on the same side: a composite
task and the single-PR task made from one of its member PRs are never split. "Held out" means held
out from policy training. All 100 tasks were used while the benchmark was developed, so this is not
an unseen test set.

`sample_task(mode="difficulty")` weights tasks by p(1-p) of their recorded solve rate
(`rlenv/sampling.py`). It is experimental: most tasks have 3 to 6 stored runs, and the rates describe
the three benchmark models, not a new policy. It is refused on anything but `split="train"`, so
held-out outcomes cannot steer sampling.

## Running the benchmark harness through the environment

`rlenv/harness_env.yaml` makes mini-swe-agent use `rlenv.harness_adapter.HarnessEnvironment`: the
harness keeps its model client, prompt, limits and grading, while container start, every command and
the submission rule go through `SQLGlotEnv.reset()` / `step()`. Each episode is also written as JSONL
when `RLENV_EPISODE_DIR` is set. A round manifest enables it with
`"agent_extra_configs": ["rlenv/harness_env.yaml"]` (see `tasks/rounds/r6_composite_rollouts.json`).

## Differences from the benchmark harness

- The harness counts model calls, and one call may contain several commands. The environment counts
  commands. `max_steps=40` is therefore a tighter limit than the benchmark's step limit of 40.
- `reset` returns the task text only. `rlenv.env.harness_prompt(text)` returns the harness's full
  instruction message (needs PyYAML and Jinja2).
- No model client, cost accounting or retry logic: the caller supplies the policy.

## Verification

```bash
python -m unittest rlenv.tests.test_rewards rlenv.tests.test_offline     # no Docker
```

The Docker checks run in `.github/workflows/rlenv-check.yml` on every push that touches `rlenv/`:

- `sqlglot__pr9088`: the harness's scripted agent, the same commands through `SQLGlotEnv`, and the
  harness run routed through `SQLGlotEnv` must all give the same submitted patch, per-test results,
  score and observations; plus empty submission, failed submit, command deadline, step limit and the
  reference patch.
- Replay of three stored model runs, one per tier (`sqlglot__pr8025`, `sqlglot__pr8574`,
  `sqlglot__w6987_6991`): their commands go through `SQLGlotEnv` and must reproduce the stored patch
  and the stored per-test results.
- Four environments in parallel: no episode sees another's files, results are independent, and
  `reset()` / `close()` leave no container behind.

## Known limits

- Grading takes 20 to 110 seconds per episode (a full test run in a fresh container). It bounds the
  throughput of any training loop built on this environment.
- Parallelism was checked with four environments on one 4-CPU machine, not at training scale.
- Parity was checked on four tasks, not on all 100.

## Not included

Per-step (shaped) rewards, snapshot/restore of an episode, vectorised environments and any policy
training. The one model experiment run through this environment is the multi-rollout round
(14 composite tasks x 8 rollouts, `analysis/reward/REPORT.md`). Windows without WSL cannot build the task images.
