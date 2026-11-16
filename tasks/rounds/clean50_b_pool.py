#!/usr/bin/env python3
"""Candidate pool and seeded shortlist for clean50 batch B (easy/mid single-PR tasks).

Batch B takes two behaviour categories (the other thread takes parse/generate/transpile output):
  B1  scope, type inference and local optimizer rules
  B2  expression API, error handling and boundary input

Automatic filters (every dropped candidate is written with its reason):
  * tier easy (<= 10 changed source lines in 1 file) or mid (<= 50 lines, not ">= 3 files and >= 25 lines")
  * subject `fix`/`feat` without `!`, not a revert
  * not referenced by a later commit (possible follow-up fix or revert)
  * the PR only adds test lines and adds at least 3 (boundary coverage is judged per task afterwards)
  * not a single-PR task already (except the two authorised spares) and not a member of any
    composite window, current or retired
  * behaviour category B1 or B2 by the rule below; everything else is left to the other thread

Category rule (first match):
  B1  a source file under sqlglot/optimizer/ or sqlglot/typing/
  B2  every source file is core API code (expressions/core.py, expressions.py, helper.py, errors.py,
      schema.py, serde.py, trie.py, time.py, diff.py, lineage.py, executor/, planner.py, jsonpath.py,
      tokens.py, tokenizer_core.py); or the subject mentions an error/boundary keyword.
      (Per-domain expression modules such as ddl.py or string.py do not count: they change with
      every new syntax feature.)
  A   otherwise (dialect / parser / generator output)
The rule only proposes a category; the per-task review can move or reject a candidate.

Order inside a (category, tier) cell: random.Random(seed).shuffle, then first-half-of-year PRs
first (stable sort), because the existing sets are heavier in the second half.

Usage: python tasks/rounds/clean50_b_pool.py --repo-dir .cache/sqlglot --candidates logs/clean50_b/candidates_2026.jsonl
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

SPARES = {8879: "B2", 9043: "B1"}
B2_FILES = ("sqlglot/expressions/core.py", "sqlglot/expressions/__init__.py", "sqlglot/expressions.py",
            "sqlglot/helper.py", "sqlglot/errors.py", "sqlglot/schema.py", "sqlglot/serde.py", "sqlglot/trie.py",
            "sqlglot/time.py", "sqlglot/diff.py", "sqlglot/lineage.py", "sqlglot/executor/", "sqlglot/planner.py",
            "sqlglot/jsonpath.py", "sqlglot/tokens.py", "sqlglot/tokenizer_core.py")
B2_WORDS = re.compile(r"(?i)\b(crash|error|raise[sd]?|exception|recursion|overflow|empty|none|null input|infinite|"
                      r"hang|invalid|malformed|unhandled|traceback|keyerror|typeerror|attributeerror|indexerror|"
                      r"valueerror|copy|deepcopy|pickle|hash|walk|traversal)\b")
QUOTA = {("B1", "easy"): 4, ("B1", "mid"): 8, ("B2", "easy"): 3, ("B2", "mid"): 5}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-dir", required=True)
    ap.add_argument("--candidates", required=True)
    ap.add_argument("--seed", type=int, default=20261117)
    ap.add_argument("--buffer", type=float, default=1.75, help="shortlist size per cell = ceil(quota * buffer)")
    ap.add_argument("--out", type=Path, default=ROOT / "tasks/rounds/clean50_b_pool.json")
    args = ap.parse_args()

    def git(*a):
        return subprocess.run(["git", "-C", args.repo_dir, *a], capture_output=True, text=True, check=True).stdout

    cands = [json.loads(l) for l in open(args.candidates)]
    used_single = {int(p.stem.split("pr")[1]) for p in (ROOT / "tasks/instances").glob("sqlglot__pr*.json")}
    composite: dict[int, list[str]] = {}
    for f in ("r4_composite.json", "r4_windows.json"):
        data = json.loads((ROOT / "tasks/rounds" / f).read_text())
        items = data.items() if isinstance(data, dict) and "windows" not in data else enumerate(data.get("windows", []))
        for wid, w in items:
            if isinstance(w, dict):
                for pr in w.get("member_prs") or w.get("prs") or w.get("members") or []:
                    composite.setdefault(int(pr if not isinstance(pr, dict) else pr["pr"]), []).append(str(w.get("id", wid)))
    # retired / excluded windows are named by their first and last PR; cover their whole PR-number range of members
    referenced = set()
    for ent in git("log", "--first-parent", "--since=2026-01-01", "--format=%s%x01%b%x02", "origin/main").split("\x02"):
        subj, _, body = ent.strip().partition("\x01")
        own = re.search(r"\(#(\d+)\)$", subj)
        referenced |= {int(n) for n in re.findall(r"#(\d{4,5})\b", subj + " " + body)} - ({int(own.group(1))} if own else set())

    kept, dropped = [], []

    def drop(c, reason):
        dropped.append({"pr": c["pr"], "date": c["date"][:10], "subject": c["subject"], "reason": reason})

    for c in cands:
        t = tier(c["src_lines_changed"], len(c["src_files"]))
        if t not in ("easy", "mid"):
            drop(c, f"size tier is {t or 'over 150 lines'}")
            continue
        m = re.match(r"(?i)\s*(fix|feat)(\([^)]*\))?(!)?:", c["subject"])
        if not m:
            drop(c, "subject is not fix/feat")
            continue
        if m.group(3):
            drop(c, "marked '!' (intentional behaviour change)")
            continue
        if re.search(r"(?i)\brevert", c["subject"]):
            drop(c, "revert")
            continue
        if c["pr"] in referenced:
            drop(c, "referenced by a later commit (possible follow-up fix or revert)")
            continue
        if c["pr"] in composite:
            drop(c, f"member of composite window(s) {sorted(set(composite[c['pr']]))}")
            continue
        if c["pr"] in used_single and c["pr"] not in SPARES:
            drop(c, "already a single-PR task")
            continue
        d = git("diff", "-U0", c["base_commit"], c["fix_commit"], "--", "tests")
        removed = sum(1 for l in d.splitlines() if l.startswith("-") and not l.startswith("---") and l[1:].strip())
        added = [l[1:] for l in d.splitlines() if l.startswith("+") and not l.startswith("+++") and l[1:].strip()
                 and not l[1:].strip().startswith(("#", "--"))]
        if removed:
            drop(c, "rewrites or removes existing test lines")
            continue
        if len(added) < 3:
            drop(c, "fewer than 3 added test lines")
            continue
        files = c["src_files"]
        if c["pr"] in SPARES:
            cat = SPARES[c["pr"]]
        elif any(f.startswith(("sqlglot/optimizer/", "sqlglot/typing/")) for f in files):
            cat = "B1"
        elif all(f.startswith(B2_FILES) for f in files) or B2_WORDS.search(c["subject"]):
            cat = "B2"
        else:
            drop(c, "category A (parse/generate/transpile output): left to the other thread")
            continue
        kept.append({"pr": c["pr"], "instance_id": f"sqlglot__pr{c['pr']}", "date": c["date"][:10], "subject": c["subject"],
                     "base_commit": c["base_commit"], "fix_commit": c["fix_commit"], "tier": t, "category": cat,
                     "src_lines_changed": c["src_lines_changed"], "src_files": files, "test_lines_added": len(added),
                     "first_half": c["date"][5:7] <= "06", "spare": c["pr"] in SPARES})

    rng = random.Random(args.seed)
    shortlist, cells = [], {}
    for (cat, t), quota in QUOTA.items():
        cell = [k for k in kept if k["category"] == cat and k["tier"] == t]
        spares = [k for k in cell if k["spare"]]
        rest = [k for k in cell if not k["spare"]]
        rng.shuffle(rest)
        rest.sort(key=lambda k: not k["first_half"])  # stable: first half of the year first
        ordered = spares + rest
        n = -(-int(quota * args.buffer * 100) // 100)
        for i, k in enumerate(ordered, 1):
            k["cell_order"] = i
        cells[f"{cat}/{t}"] = {"quota": quota, "pool": len(cell), "pool_first_half": sum(k["first_half"] for k in cell),
                               "shortlisted": min(n, len(ordered)), "order": [k["pr"] for k in ordered]}
        shortlist += ordered[:n]
    reasons: dict[str, int] = {}
    for d in dropped:
        key = re.sub(r"\[.*\]", "[...]", d["reason"])
        reasons[key] = reasons.get(key, 0) + 1
    out = {"seed": args.seed, "sqlglot_origin_main": git("rev-parse", "origin/main").strip(),
           "candidates": len(cands), "kept": len(kept), "dropped_by_reason": reasons, "cells": cells,
           "shortlist": [k["pr"] for k in shortlist], "pool": kept, "dropped": dropped}
    args.out.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({"candidates": len(cands), "kept": len(kept), "dropped_by_reason": reasons}, indent=1))
    for name, c in cells.items():
        print(name, {k: v for k, v in c.items() if k != "order"}, c["order"][:c["shortlisted"]])
    print("composite PRs known:", len(composite))


if __name__ == "__main__":
    main()
