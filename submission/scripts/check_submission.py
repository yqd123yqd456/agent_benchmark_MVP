#!/usr/bin/env python3
"""Static checks of the delivery tree. No Docker, no network, no API.

Checks (each prints PASS / FAIL / WARN; exit code 1 on any FAIL):
  manifest      100 slots, unique ids, no upstream PR shared by two selected tasks, every complete
                task has its files and the checksums recorded in the manifest still match
  isolation     the agent-facing dataset rows contain only public fields; hidden material is not
                referenced by the agent image build files
  results       per_task.csv has slots x conditions rows and agrees with summary.json; every
                referenced evidence file exists
  links         relative links in the submission Markdown files resolve
  paths         no absolute developer-machine path in the files written for the delivery
  secrets       credential patterns in the delivery tree (matches are located, never printed)

Usage: python submission/scripts/check_submission.py [--root DIR] [--strict]
       --root   check an unpacked package instead of the repository
       --strict treat pending tasks and missing runs as FAIL (use for the final package)
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

from _secrets import scan

RESULTS = {"PASS": 0, "FAIL": 0, "WARN": 0}
TEXT_SUFFIXES = {".md", ".json", ".jsonl", ".py", ".sh", ".yaml", ".yml", ".txt", ".csv", ".patch", ".log", ".cfg", ".toml"}
ABS_PATH = re.compile(r"(?:[A-Za-z]:\\Users\\|/c/Users/|/Users/[A-Za-z]|/home/(?!runner|codespace|user\b)[a-z][\w.-]+/|OneDrive)")
# repo and base_commit name the public upstream start state; nothing about the fix or the tests.
PUBLIC_DATASET_FIELDS = {"instance_id", "problem_statement", "image_name", "repo", "base_commit"}


def report(level: str, name: str, detail: str = "") -> None:
    RESULTS[level] += 1
    print(f"{level:4} {name}" + (f": {detail}" if detail else ""))


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def check_manifest(root: Path, strict: bool) -> dict:
    m = json.loads((root / "submission/tasks/manifest.json").read_text())
    tasks = m["tasks"]
    ids = [t["task_id"] for t in tasks]
    report("PASS" if len(tasks) == 100 else "FAIL", "manifest has 100 slots", str(len(tasks)))
    report("PASS" if len(set(ids)) == len(ids) else "FAIL", "task ids are unique")
    complete = [t for t in tasks if t["selection"] == "selected"]
    pending = [t for t in tasks if t["selection"] == "pending"]
    report("PASS" if not pending else ("FAIL" if strict else "WARN"), "no pending task slots", f"{len(pending)} pending, {len(complete)} complete")
    seen, dup = {}, []
    for t in complete:
        for p in t["source_prs"]:
            if p in seen:
                dup.append(f"#{p}: {seen[p]} / {t['task_id']}")
            seen[p] = t["task_id"]
    disclosed = m.get("overlap_policy", {}).get("mode") == "disclose" and len(m.get("disclosed_overlaps", {}).get("by_pr", {})) == len(dup)
    report("PASS" if not dup else ("WARN" if disclosed else "FAIL"),
           "no upstream PR is used by two selected tasks" + (" (overlaps are disclosed in the manifest)" if dup and disclosed else ""),
           "; ".join(dup))
    bad = []
    for t in complete:
        em = t["evaluator_material"]
        for path, digest in ((t["prompt_file"], t["prompt_sha256"]), (em["spec"], em["spec_sha256"]),
                             (em["tests"], em["tests_sha256"]), (em["reference_patch"], em["reference_patch_sha256"])):
            f = root / path
            if not f.is_file():
                bad.append(f"missing {path}")
            elif sha(f) != digest:
                bad.append(f"checksum changed {path}")
        if not (root / "tasks/instances" / f"{t['task_id']}.json").is_file():
            bad.append(f"missing instance {t['task_id']}")
        if not t["base_sha"] or not (root / t["prompt_file"]).read_text(encoding="utf-8").strip():
            bad.append(f"no starting state or empty prompt {t['task_id']}")
    report("PASS" if not bad else "FAIL", "files and checksums of complete tasks", "; ".join(bad[:8]))
    warned = [t["task_id"] for t in complete if t.get("warnings")]
    if warned:
        report("WARN", "tasks with validation warnings", ", ".join(warned))
    return m


def check_isolation(root: Path) -> None:
    bad = []
    for f in sorted((root / "dataset").rglob("*.jsonl")) if (root / "dataset").exists() else []:
        for line in f.read_text(encoding="utf-8").splitlines():
            extra = set(json.loads(line)) - PUBLIC_DATASET_FIELDS if line.strip() else set()
            if extra:
                bad.append(f"{f.relative_to(root).as_posix()}: {sorted(extra)}")
                break
    report("PASS" if not bad else "FAIL", "agent-facing dataset rows hold public fields only", "; ".join(bad[:5]))
    leaks = [f.name for f in (root / "environment").glob("Dockerfile*") if re.search(r"hidden|reference\.patch|tests\.tar", f.read_text())]
    report("PASS" if not leaks else "FAIL", "image build files do not reference hidden material", ", ".join(leaks))
    inside = [p.as_posix() for p in (root / "tasks").rglob("*") if p.name in ("reference.patch", "tests.tar", "spec.json")]
    report("PASS" if not inside else "FAIL", "no evaluator material under tasks/", ", ".join(inside[:5]))


def check_results(root: Path, manifest: dict, strict: bool) -> None:
    res = root / "submission/results"
    rows = list(csv.DictReader(open(res / "per_task.csv", encoding="utf-8")))
    summary = json.loads((res / "summary.json").read_text())
    n_cond = len(summary["protocol"]["conditions"])
    report("PASS" if len(rows) == len(manifest["tasks"]) * n_cond else "FAIL", "per_task.csv has slots x conditions rows", str(len(rows)))
    keys = {(r["task_id"], r["condition"]) for r in rows}
    report("PASS" if len(keys) == len(rows) else "FAIL", "one row per task x condition")
    bad = []
    for c in summary["protocol"]["conditions"]:
        mine = [r for r in rows if r["condition"] == c["name"]]
        if sum(r["status"] == "resolved" for r in mine) != summary["overall"][c["name"]]["resolved"]:
            bad.append(c["name"])
        if any(r["model"] != c["model"] for r in mine):
            bad.append(c["name"] + " model id")
    report("PASS" if not bad else "FAIL", "summary.json agrees with per_task.csv", ", ".join(bad))
    gaps = [r for r in rows if r["status"] in ("missing", "pending_task", "infra_error")]
    report("PASS" if not gaps else ("FAIL" if strict else "WARN"), "all task x condition records present",
           f"{len(rows) - len(gaps)} of {len(rows)} present")
    graders = {r["grader_version"] for r in rows if r["grader_version"]}
    report("PASS" if len(graders) <= 1 else "FAIL", "one grader version in the final table", ", ".join(sorted(graders)))
    lost = [r[k] for r in rows for k in ("score_file", "trajectory_file") if r[k] and not (root / r[k]).is_file()]
    if lost and not (root / "runs").exists():
        report("WARN", "evidence files are not in this tree (shipped in the evidence archive)", str(len(lost)))
    else:
        report("PASS" if not lost else "FAIL", "evidence files referenced by per_task.csv exist", "; ".join(lost[:5]))


def check_links(root: Path) -> None:
    bad = []
    for md in sorted((root / "submission").rglob("*.md")):
        for target in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", md.read_text(encoding="utf-8")):
            if re.match(r"[a-z]+://|mailto:", target):
                continue
            if not (md.parent / target).exists() and not (root / target).exists():
                bad.append(f"{md.relative_to(root).as_posix()} -> {target}")
    report("PASS" if not bad else "FAIL", "relative links in submission Markdown resolve", "; ".join(bad[:8]))


def delivery_files(root: Path):
    for top in ("submission", "environment", "eval", "bench", "scripts", "tasks", "README.md", ".github"):
        p = root / top
        if p.is_file():
            yield p
        elif p.is_dir():
            yield from (f for f in p.rglob("*") if f.is_file() and "__pycache__" not in f.parts)


def check_paths_and_secrets(root: Path, wide: bool) -> None:
    paths, secrets = [], []
    files = list(delivery_files(root))
    if wide:  # evidence: trajectories, logs, results
        files += [f for top in ("runs", "results", "logs", "hidden", "dataset", "validation", "docs", "research")
                  if (root / top).is_dir() for f in (root / top).rglob("*") if f.is_file()]
    for f in files:
        if f.suffix.lower() not in TEXT_SUFFIXES or f.stat().st_size > 30_000_000:
            continue
        text = f.read_text(encoding="utf-8", errors="replace")
        rel = f.relative_to(root).as_posix()
        if rel.startswith("submission/") and "scripts/check_submission.py" not in rel and ABS_PATH.search(text):
            paths.append(rel)
        if "scripts/_secrets.py" in rel:
            continue
        for name, line in scan(text)[:3]:
            secrets.append(f"{rel}:{line} ({name})")
    report("PASS" if not paths else "FAIL", "no developer-machine absolute paths in submission/", "; ".join(paths[:8]))
    report("PASS" if not secrets else "FAIL", f"no credential patterns in {len(files)} files", "; ".join(secrets[:12]))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[2]))
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--no-evidence-scan", action="store_true", help="scan only code and documents, not runs/results/logs")
    args = ap.parse_args()
    root = Path(args.root).resolve()
    manifest = check_manifest(root, args.strict)
    check_isolation(root)
    check_results(root, manifest, args.strict)
    check_links(root)
    check_paths_and_secrets(root, wide=not args.no_evidence_scan)
    print(f"\n{RESULTS['PASS']} passed, {RESULTS['WARN']} warnings, {RESULTS['FAIL']} failed")
    return 1 if RESULTS["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
