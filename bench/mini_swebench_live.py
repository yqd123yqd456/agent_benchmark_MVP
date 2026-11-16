#!/usr/bin/env python3
"""Thin launcher around mini-swe-agent's own `mini-extra swebench` batch runner.

The upstream runner writes a trajectory only when an instance ends. For live monitoring this
launcher adds live trajectories, per-phase timing, and command process-group cleanup.
Protocol v2 uses the same execution rules for all models. Final trajectory and prediction
formats remain compatible with upstream mini-swe-agent 2.4.6.

Usage: identical to `mini-extra swebench` (see `--help`).
"""
import json
import base64
import hashlib
import shlex
import sys
import threading
import time
from pathlib import Path

from minisweagent.run.benchmarks import swebench
from minisweagent.run.benchmarks.utils.common import ProgressTrackingAgent


def _output_dir(argv: list[str]) -> Path:
    for i, a in enumerate(argv):
        if a in ("-o", "--output") and i + 1 < len(argv):
            return Path(argv[i + 1])
        if a.startswith("--output="):
            return Path(a.split("=", 1)[1])
    return Path("")


OUT = _output_dir(sys.argv)
PROTOCOL = "sqlglot-runtime-v2"
SUPERVISOR = base64.b64encode(Path(__file__).with_name("command_supervisor.py").read_bytes()).decode()


def supervised_command(command: str, timeout: float) -> str:
    loader = f"import base64; exec(compile(base64.b64decode({SUPERVISOR!r}), '<command_supervisor>', 'exec'))"
    return shlex.join(["python", "-c", loader, json.dumps({"command": command, "timeout": timeout})])


class LiveAgent(ProgressTrackingAgent):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        inst_dir = OUT / self.instance_id
        inst_dir.mkdir(parents=True, exist_ok=True)
        self.timing_path = inst_dir / "timing.jsonl"
        self.timing_lock = threading.Lock()
        self.timing_totals = {"model_query_seconds": 0.0, "tool_seconds": 0.0, "command_timeouts": 0}
        self.config.output_path = inst_dir / f"{self.instance_id}.live.traj.json"
        (inst_dir / "started.json").write_text(json.dumps({
            "instance_id": self.instance_id, "agent_started_at": time.time(),
            "container_id": getattr(self.env, "container_id", None)}))
        # Wrap only this agent's environment; preserve upstream submission detection.
        original_execute = self.env.execute
        self._original_execute = original_execute
        self._had_instance_execute = "execute" in vars(self.env)

        def execute(action, cwd="", *, timeout=None):
            limit = timeout if timeout is not None else self.env.config.timeout
            command = action.get("command", "")
            t0, wall = time.perf_counter(), time.time()
            result, outcome = None, "returned"
            try:
                result = original_execute({**action, "command": supervised_command(command, limit)},
                                          cwd, timeout=limit + 15)
                return result
            except BaseException as exc:
                outcome = type(exc).__name__
                raise
            finally:
                self.record_timing("tool", t0, wall, outcome=outcome,
                                   returncode=result.get("returncode") if result else None,
                                   command_sha256=hashlib.sha256(command.encode()).hexdigest())

        self.env.execute = execute

    def run(self, *args, **kwargs):
        try:
            return super().run(*args, **kwargs)
        finally:
            # Break the wrapper's env -> closure -> agent cycle so upstream's
            # environment destructor still cleans containers promptly.
            if self._had_instance_execute:
                self.env.execute = self._original_execute
            else:
                del self.env.execute

    def record_timing(self, phase, t0, wall, **fields):
        duration = time.perf_counter() - t0
        event = {"phase": phase, "started_at": wall, "duration_s": duration, **fields}
        with self.timing_lock:
            self.timing_totals[f"{phase}_seconds"] += duration
            if phase == "tool" and fields.get("returncode") == 124:
                self.timing_totals["command_timeouts"] += 1
            with self.timing_path.open("a") as out:
                out.write(json.dumps(event) + "\n")

    def query(self):
        t0, wall = time.perf_counter(), time.time()
        outcome = "returned"
        try:
            return super().query()
        except BaseException as exc:
            outcome = type(exc).__name__
            raise
        finally:
            self.record_timing("model_query", t0, wall, outcome=outcome)

    def serialize(self, *extra_dicts):
        with self.timing_lock:
            timing = dict(self.timing_totals)
        return super().serialize({"info": {"runtime_protocol": PROTOCOL, "timing": timing}}, *extra_dicts)


swebench.ProgressTrackingAgent = LiveAgent

if __name__ == "__main__":
    swebench.app()
