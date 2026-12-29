"""Lets the benchmark harness (mini-swe-agent) run its episodes through `SQLGlotEnv`.

With `rlenv/harness_env.yaml` added to the agent configuration, mini-swe-agent uses this class
instead of its own Docker environment. The model client, the prompt, the step/cost/wall-time limits
and the trajectory writer stay those of the harness; container start, every command and the
submission rule go through `SQLGlotEnv.reset()` and `SQLGlotEnv.step()`. Grading stays with the
harness (bench/round.py calls the same grader), so results are directly comparable with the stored
benchmark records.

The batch runner tells a custom environment class neither the image nor the task. The configuration
therefore sets `run.env_startup_command` to "__RLENV_RESET__ <instance id>", which the runner sends
as the first command; `execute` turns it into `reset(task_id)`.

If RLENV_EPISODE_DIR is set, each episode is also written there in the rlenv JSONL format.
"""
from __future__ import annotations

import logging
import os
import platform
from pathlib import Path
from typing import Any

from minisweagent.environments.docker import DockerEnvironmentConfig
from minisweagent.exceptions import Submitted
from minisweagent.utils.serialize import recursive_merge

from .env import SQLGlotEnv

RESET_PREFIX = "__RLENV_RESET__"


class HarnessEnvironment:
    def __init__(self, *, logger: logging.Logger | None = None, **kwargs):
        kwargs.setdefault("image", "selected-by-reset")
        self.config = DockerEnvironmentConfig(**kwargs)
        self.logger = logger or logging.getLogger("minisweagent.environment")
        self.env: SQLGlotEnv | None = None
        self.container_id: str | None = None
        self._exported = False

    # ---- mini-swe-agent Environment protocol
    def get_template_vars(self, **kwargs) -> dict[str, Any]:
        return recursive_merge(self.config.model_dump(), platform.uname()._asdict(), kwargs)

    def serialize(self) -> dict:
        return {"info": {"config": {"environment": self.config.model_dump(mode="json"),
                                    "environment_type": f"{self.__class__.__module__}.{self.__class__.__name__}"},
                         "rlenv": {"episode_id": self.env.episode.episode_id if self.env and self.env.episode else None,
                                   "steps_through_env": self.env.steps if self.env else 0}}}

    def _run_arg(self, flag: str, default: str | None) -> str | None:
        ra = self.config.run_args
        return ra[ra.index(flag) + 1] if flag in ra and ra.index(flag) + 1 < len(ra) else default

    def _reset(self, task_id: str) -> None:
        if self._run_arg("--network", None) != "none":
            raise RuntimeError("the harness configuration must run task containers with --network none")
        # Limits are enforced by the harness agent; the environment itself never truncates here.
        self.env = SQLGlotEnv(max_steps=10 ** 9, wall_time=10 ** 7, command_timeout=self.config.timeout,
                              cpus=self._run_arg("--cpus", "1"), memory=self._run_arg("--memory", "3g"),
                              container_seconds=7200)
        _, info = self.env.reset(task_id)
        self.container_id = self.env.container
        self.config.image = info["image"]
        self.logger.info(f"rlenv episode {self.env.episode.episode_id} for {task_id} in container {self.container_id}")

    def execute(self, action: dict, cwd: str = "", *, timeout: int | None = None) -> dict[str, Any]:
        command = action.get("command", "")
        if command.startswith(RESET_PREFIX):
            self._reset(command.split()[1])
            return {"output": "", "returncode": 0, "exception_info": ""}
        if self.env is None:
            raise RuntimeError("no episode: the configuration must set run.env_startup_command (see rlenv/harness_env.yaml)")
        obs, _, terminated, _, _ = self.env.step(command, supervised=False, timeout=timeout or self.config.timeout, grade=False)
        output = {"output": obs["output"], "returncode": obs["returncode"], "exception_info": obs["exception_info"]}
        if terminated:
            submission = self.env.last_patch or ""
            self._export()
            raise Submitted({"role": "exit", "content": submission,
                             "extra": {"exit_status": "Submitted", "submission": submission}})
        return output

    def _export(self) -> None:
        out = os.getenv("RLENV_EPISODE_DIR")
        if self._exported or not out or not self.env or not self.env.episode:
            return
        self._exported = True
        try:
            self.env.export_trajectory(Path(out) / f"{self.env.task_id}__{self.env.episode.episode_id}.jsonl")
        except OSError as e:
            self.logger.warning(f"could not write the rlenv episode: {e}")

    def cleanup(self) -> None:
        env = getattr(self, "env", None)
        if env is not None:
            env.end_episode("ended_by_harness")     # no-op if the episode already ended with a submission
            self._export()
            env.close()

    def __del__(self):
        self.cleanup()
