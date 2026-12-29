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
| `sample_task(tier=None, kind=None)` | seeded draw from the 100 tasks (`normal` / `hard` / `composite`) |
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
the harness's scripted agent and the same commands through `SQLGlotEnv` must give the same
submitted patch, the same per-test results, the same score and the same observations; plus empty
submission, failed submit, command deadline, step limit and the reference patch. All on
`sqlglot__pr9088` only.

## Not included

Per-step (shaped) rewards, snapshot/restore of an episode, vectorised environments, any policy
training, and any new model run. Windows without WSL cannot build the task images.
