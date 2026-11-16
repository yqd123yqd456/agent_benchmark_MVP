#!/usr/bin/env python3
"""Fix the round-5 candidate pool: every unused hard-tier single-PR candidate, in a seeded order.

Same filters as tasks/select_round.py (imported from it where possible), but without the
per-area / per-month caps and without a shortlist size: the output is the whole pool.

Stages (printed and stored):
  candidates          merged 2026 PRs that change only sqlglot/**.py and tests/** (list_candidates.py)
  hard_by_size        51-150 changed source lines, or >= 3 source files with >= 25 lines
  hard_after_filters  subject fix/feat without '!', not referenced by a later commit,
                      tests only add lines, >= 6 added test lines
  used                already a single-PR task (tasks/instances/sqlglot__pr*.json) when this was run
  pool                hard_after_filters minus used  -> round-5 candidates

Order: random.Random(seed).shuffle over the pool in candidate-file order (the same shuffle
select_round.py applies; with no PR metadata available its issue-first sort is a no-op).

Usage: python tasks/rounds/r5_pool.py --repo-dir .cache/sqlglot --candidates cands.jsonl --out tasks/rounds/r5_hardpool.json
"""
import argparse
import json
import random
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tasks"))
from select_round import tier  # noqa: E402

INTERNAL = re.compile(r"\.args\[|\.args\.get\(|assertIsInstance|assert_is\(|\bexp\.[A-Z]\w+")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-dir", required=True)
    ap.add_argument("--candidates", required=True)
    ap.add_argument("--seed", type=int, default=20261115)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()

    def git(*a):
        return subprocess.run(["git", "-C", args.repo_dir, *a], capture_output=True, text=True, check=True).stdout

    cands = [json.loads(l) for l in open(args.candidates)]
    used = {int(p.stem.split("pr")[1]) for p in (ROOT / "tasks/instances").glob("sqlglot__pr*.json")}
    composite = {}
    comp_file = ROOT / "tasks/rounds/r4_composite.json"
    if comp_file.exists():
        for wid, w in json.loads(comp_file.read_text()).items():
            for pr in w.get("member_prs", []):
                composite.setdefault(pr, []).append(wid)
    referenced = set()
    for ent in git("log", "--first-parent", "--since=2026-01-01", "--format=%s%x01%b%x02", "origin/main").split("\x02"):
        subj, _, body = ent.strip().partition("\x01")
        own = re.search(r"\(#(\d+)\)$", subj)
        referenced |= {int(n) for n in re.findall(r"#(\d{4,5})\b", subj + " " + body)} - ({int(own.group(1))} if own else set())

    stages = {"candidates": len(cands), "hard_by_size": 0, "dropped_not_fix_feat_or_breaking": 0,
              "dropped_referenced_later": 0, "dropped_test_rewrite_or_lt6_added": 0, "hard_after_filters": 0,
              "used_as_single_task": 0}
    pool, used_hard = [], []
    for c in cands:
        if tier(c["src_lines_changed"], len(c["src_files"])) != "hard":
            continue
        stages["hard_by_size"] += 1
        m = re.match(r"(?i)\s*(fix|feat)(\([^)]*\))?(!)?:", c["subject"])
        if not m or m.group(3):
            stages["dropped_not_fix_feat_or_breaking"] += 1
            continue
        if c["pr"] in referenced:
            stages["dropped_referenced_later"] += 1
            continue
        d = git("diff", "-U0", c["base_commit"], c["fix_commit"], "--", "tests")
        removed = sum(1 for l in d.splitlines() if l.startswith("-") and not l.startswith("---") and l[1:].strip())
        added = [l[1:] for l in d.splitlines() if l.startswith("+") and not l.startswith("+++") and l[1:].strip()
                 and not l[1:].strip().startswith(("#", "--"))]
        if removed or len(added) < 6:
            stages["dropped_test_rewrite_or_lt6_added"] += 1
            continue
        stages["hard_after_filters"] += 1
        if c["pr"] in used:
            stages["used_as_single_task"] += 1
            used_hard.append(c["pr"])
            continue
        pool.append({"pr": c["pr"], "instance_id": f"sqlglot__pr{c['pr']}", "date": c["date"][:10],
                     "subject": c["subject"], "base_commit": c["base_commit"], "fix_commit": c["fix_commit"],
                     "src_lines_changed": c["src_lines_changed"], "src_files": c["src_files"],
                     "test_lines_added": len(added),
                     "tests_reference_internals": any(INTERNAL.search(l) for l in added if "validate_" not in l),
                     "composite_overlap": composite.get(c["pr"], []),
                     "ai_tagged_upstream": bool(re.search(r"CODEX|CLAUDE", c["subject"]))})
    random.Random(args.seed).shuffle(pool)
    for i, p in enumerate(pool, 1):
        p["order"] = i
    stages["pool"] = len(pool)
    out = {"created_utc": subprocess.run(["date", "-u", "+%Y-%m-%dT%H:%M:%SZ"], capture_output=True, text=True).stdout.strip(),
           "sqlglot_origin_main": git("rev-parse", "origin/main").strip(), "seed": args.seed, "stages": stages,
           "used_hard_prs": sorted(used_hard), "pool": pool}
    args.out.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(stages))
    print("overlap with composite tasks:", [(p["pr"], p["composite_overlap"]) for p in pool if p["composite_overlap"]])
    print("order:", " ".join(str(p["pr"]) for p in pool))


if __name__ == "__main__":
    main()
