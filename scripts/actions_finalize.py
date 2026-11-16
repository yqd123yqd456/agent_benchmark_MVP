#!/usr/bin/env python3
"""Last step of one GitHub Actions task job (runs even after a failure or timeout of earlier steps).

  * writes <log-dir>/job_meta.json: identity of the job, step outcomes, phase times, exit reason;
  * removes copies of the reference patch from the evidence directories;
  * scans the evidence for credential-like strings (same patterns as scripts/round_commit.sh).
Prints `scan_ok=true|false` to GITHUB_OUTPUT; the upload step is skipped when the scan finds something.

Step outcomes are passed in the environment as OUTCOME_<STEP>=success|failure|cancelled|skipped.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import time
from pathlib import Path

CREDENTIAL = re.compile(r"sk-ant-[A-Za-z0-9_-]{8,}|sk-proj-[A-Za-z0-9_-]{8,}|sk-[A-Za-z0-9]{32,}|"
                        r"x-api-key: *[A-Za-z0-9]|Bearer [A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{30,}")
ROUND_RC = {0: "completed", 2: "run directory already existed", 3: "pre-check failed (see precheck.json)",
            4: "model access check failed; no agent was started"}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--log-dir", type=Path, required=True)
    ap.add_argument("--evidence", type=Path, nargs="+", required=True, help="directories that will be uploaded")
    ap.add_argument("--meta", required=True, help="JSON object with the job's matrix entry and run identifiers")
    args = ap.parse_args()
    args.log_dir.mkdir(parents=True, exist_ok=True)

    outcomes = {k[8:].lower(): v for k, v in os.environ.items() if k.startswith("OUTCOME_")}
    phases: dict[str, dict] = {}
    pf = args.log_dir / "phases.jsonl"
    if pf.exists():
        for line in pf.read_text().splitlines():
            e = json.loads(line)
            phases.setdefault(e["phase"], {})[e["event"]] = e["t"]
    for p in phases.values():
        p["seconds"] = p["end"] - p["start"] if "start" in p and "end" in p else None

    rc_file = args.log_dir / "task_rc"
    rc = int(rc_file.read_text().strip()) if rc_file.exists() and rc_file.read_text().strip().lstrip("-").isdigit() else None
    if outcomes.get("prepare") != "success":
        reason, infra = f"environment preparation {outcomes.get('prepare')}", True
    elif outcomes.get("reference") != "success":
        reason, infra = f"reference patch check {outcomes.get('reference')} on this runner", True
    elif outcomes.get("task") == "success":
        reason, infra = "completed", False
    elif outcomes.get("task") == "cancelled":
        reason, infra = "task step cancelled or job timed out; evidence may be incomplete", True
    else:
        reason, infra = ROUND_RC.get(rc, f"task step {outcomes.get('task')} (exit code {rc})"), True

    removed = []
    for d in args.evidence:
        for f in d.glob("**/reference_check/**/*.patch") if d.exists() else []:
            f.unlink()
            removed.append(str(f))

    hits = []
    for d in args.evidence:
        for f in (p for p in d.rglob("*") if d.exists() and p.is_file()):
            try:
                if CREDENTIAL.search(f.read_text(errors="replace")):
                    hits.append(str(f))
            except OSError:
                pass

    meta = {**json.loads(args.meta), "finalized_at": time.time(), "step_outcomes": outcomes, "phases": phases,
            "task_exit_code": rc, "exit_reason": reason, "infrastructure_failure": infra,
            "evidence_possibly_incomplete": outcomes.get("task") in ("cancelled", None),
            "reference_patch_copies_removed": len(removed), "credential_scan_hits": hits,
            "github": {k: os.getenv(k) for k in ("GITHUB_RUN_ID", "GITHUB_RUN_ATTEMPT", "GITHUB_JOB", "GITHUB_SHA",
                                                 "GITHUB_WORKFLOW", "GITHUB_REPOSITORY", "RUNNER_NAME")}}
    (args.log_dir / "job_meta.json").write_text(json.dumps(meta, indent=1))
    print(json.dumps({k: meta[k] for k in ("key", "exit_reason", "infrastructure_failure", "step_outcomes")}))
    if hits:
        print(f"CREDENTIAL-LIKE STRING in {len(hits)} file(s); evidence will NOT be uploaded: {hits}")
    out = os.getenv("GITHUB_OUTPUT")
    if out:
        with open(out, "a") as f:
            f.write(f"scan_ok={'false' if hits else 'true'}\n")


if __name__ == "__main__":
    main()
