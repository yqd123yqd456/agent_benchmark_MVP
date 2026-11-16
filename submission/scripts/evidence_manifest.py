#!/usr/bin/env python3
"""Index the raw evidence behind the result tables, with provenance and checksums.

Output: submission/results/evidence_manifest.json
  runs      - one entry per run directory used or seen: git commit that added its summary, GitHub
              Actions run id and code sha (when recorded), grader versions, protocol limits
  records   - for every row of per_task.csv that has a record: score file, test results, submitted
              patch and trajectory, each with sha256
  artifacts - (with --artifacts) the GitHub Actions artifact list of the repository as returned by
              the API (id, name, size, sha256 digest, run id); nothing is downloaded

Usage: python submission/scripts/evidence_manifest.py [--artifacts OWNER/REPO]
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import subprocess
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SUB = ROOT / "submission"


def sha(path: Path) -> str | None:
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def git(*args: str) -> str:
    try:
        return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, timeout=60).stdout.strip()
    except Exception:
        return ""


def entry(rel: str) -> dict | None:
    p = ROOT / rel
    return {"path": rel, "sha256": sha(p), "bytes": p.stat().st_size} if rel and p.is_file() else None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--artifacts", metavar="OWNER/REPO", help="also list GitHub Actions artifacts (needs gh)")
    args = ap.parse_args()
    records = list(csv.DictReader(open(SUB / "results" / "all_records.csv", encoding="utf-8")))
    per_task = list(csv.DictReader(open(SUB / "results" / "per_task.csv", encoding="utf-8")))

    runs = defaultdict(lambda: {"records": 0, "conditions": set(), "grader_versions_at_run": set(), "github_run_ids": set(),
                                "code_shas": set(), "limits": set(), "states": set()})
    for r in records:
        top = r["run_id"].split("/")[0]
        e = runs[top]
        e["records"] += 1
        e["conditions"].add(f"{r['condition']}={r['model']}")
        e["grader_versions_at_run"].add(r["orig_grader_version"])
        e["states"].add(r["run_state"])
        e["limits"].add(f"steps={r['step_limit']},wall={r['wall_time']}")
        if r["github_run_id"]:
            e["github_run_ids"].add(r["github_run_id"])
        if r["code_sha"]:
            e["code_shas"].add(r["code_sha"])
    used = {r["run_id"].split("/")[0] for r in per_task if r["run_id"]}
    run_list = []
    for top, e in sorted(runs.items()):
        added = git("log", "--diff-filter=A", "--format=%H %cI", "--", f"runs/{top}").splitlines()
        run_list.append({"run": top, "used_in_final_tables": top in used, "evidence_dirs": [f"runs/{top}", f"results/{top}"],
                         "evidence_added_in_commit": added[-1].split()[0] if added else None,
                         "evidence_added_at": added[-1].split()[1] if added else None,
                         **{k: sorted(x for x in v if x) if isinstance(v, set) else v for k, v in e.items()}})

    rec_list = []
    for r in per_task:
        if not r["score_file"]:
            continue
        d = Path(r["score_file"]).parent.as_posix()
        rec_list.append({"task_id": r["task_id"], "condition": r["condition"], "run_id": r["run_id"],
                         "task_version": r["task_version"], "grader_version": r["grader_version"], "regrade": r["regrade"],
                         "files": [x for x in (entry(r["score_file"]), entry(f"{d}/test_results.json"),
                                               entry(f"{d}/submitted.patch"), entry(r["trajectory_file"])) if x]})

    out = {"repository_head": git("rev-parse", "HEAD"), "branch": git("rev-parse", "--abbrev-ref", "HEAD"),
           "runs": run_list, "records": rec_list}
    if args.artifacts:
        raw = subprocess.run(["gh", "api", "--paginate", f"repos/{args.artifacts}/actions/artifacts?per_page=100",
                              "-q", ".artifacts[] | {id, name, size_in_bytes, digest, expired, created_at, "
                                    "run_id: .workflow_run.id, head_sha: .workflow_run.head_sha, head_branch: .workflow_run.head_branch}"],
                             capture_output=True, text=True, timeout=300).stdout
        arts = [json.loads(line) for line in raw.splitlines() if line.strip()]
        by_run = defaultdict(lambda: {"artifacts": 0, "bytes": 0})
        for a in arts:
            by_run[str(a["run_id"])]["artifacts"] += 1
            by_run[str(a["run_id"])]["bytes"] += a["size_in_bytes"]
        committed = {i for r in run_list for i in r["github_run_ids"]}
        out["actions_artifacts"] = {
            "repository": args.artifacts, "note": "listing only; the evidence of completed rounds is committed under runs/ and results/",
            "by_run": {k: {**v, "evidence_committed_in_this_tree": k in committed} for k, v in sorted(by_run.items())},
            "artifacts": arts}
    (SUB / "results" / "evidence_manifest.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(run_list)} runs, {len(rec_list)} records, {len(out.get('actions_artifacts', {}).get('artifacts', []))} artifacts listed")
    for k, v in out.get("actions_artifacts", {}).get("by_run", {}).items():
        print(f"  actions run {k}: {v['artifacts']} artifacts, {v['bytes'] / 1e6:.1f} MB, committed here: {v['evidence_committed_in_this_tree']}")


if __name__ == "__main__":
    main()
