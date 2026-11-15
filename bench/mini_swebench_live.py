#!/usr/bin/env python3
"""Thin launcher around mini-swe-agent's own `mini-extra swebench` batch runner.

The upstream runner writes a trajectory only when an instance ends. For live monitoring this
launcher swaps in an agent subclass that (a) records a start marker and (b) saves a live copy
of the trajectory after every step. Agent logic, prompts, limits, environment and the final
`<id>.traj.json` / `preds.json` outputs are untouched upstream code.

Usage: identical to `mini-extra swebench` (see `--help`).
"""
import json
import sys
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


class LiveAgent(ProgressTrackingAgent):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        inst_dir = OUT / self.instance_id
        inst_dir.mkdir(parents=True, exist_ok=True)
        self.config.output_path = inst_dir / f"{self.instance_id}.live.traj.json"
        (inst_dir / "started.json").write_text(json.dumps({
            "instance_id": self.instance_id, "agent_started_at": time.time(),
            "container_id": getattr(self.env, "container_id", None)}))


swebench.ProgressTrackingAgent = LiveAgent

if __name__ == "__main__":
    swebench.app()
