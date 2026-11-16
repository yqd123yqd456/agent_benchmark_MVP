#!/usr/bin/env python3
"""Candidate pool and seeded draw for clean50 batch A (single-PR, easy/mid, parse + generation).

Categories (by the main user-visible behaviour, decided from the PR subject; reviewed by hand):
  A1 parsing, syntax, identifiers, type-name recognition
  A2 SQL generation and cross-dialect transpilation
PRs whose main point is an exception / crash / error type belong to another batch and are dropped,
as are optimizer, executor, lineage and schema changes.

Hard filters
  * 2026 first-parent squash commit that changes only sqlglot/**.py and tests/**
  * subject starts with fix/feat and has no `!` (intentional behaviour change)
  * only adds test lines (>= 6), none removed; added tests do not assert internals
  * not referenced by a later commit, not a revert
  * underlying PR not used by any existing single task (incl. spares) or by any composite window
    (incl. retired/excluded windows)
Size labels (same line count as tasks/list_candidates.py: added + deleted lines under sqlglot/)
  easy: <= 10 lines in exactly 1 source file
  mid : <= 50 lines, excluding ">= 3 source files and >= 25 lines"
Draw: per (category, size) stratum, PRs with a linked issue first, then first-half-2026 PRs, then a
shuffle with seed 20261116; at most 2 per dialect/area per category and 2 per month per stratum.

Usage: python tasks/select_clean50_a.py --out tasks/rounds/clean50_a_pool.json
"""
import argparse
import glob
import json
import random
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INTERNAL_RE = re.compile(r"\.args\[|\.args\.get|assertIsInstance|assertIsNone|\.find\(|\.find_all\(|assertLogs|assertRaises")
ISSUE_RE = re.compile(r"(?i)\b(?:fix(?:es|ed)?|close[sd]?|resolve[sd]?)\s+(?:https://github\.com/tobymao/sqlglot/issues/|#)(\d+)")
ERROR_RE = re.compile(r"(?i)crash|error|raise|exception|keyerror|attributeerror|typeerror|infinite|hang|recursion|leak")
OTHER_RE = re.compile(r"(?i)optimizer|executor|lineage|schema|annotat|qualify|simplify|scope|planner|diff\b|typing")
GEN_RE = re.compile(r"(?i)transpil|generat|preserve|semantic|->| to (duckdb|bigquery|snowflake|spark|trino|presto|postgres|mysql|tsql|oracle|clickhouse|databricks)|emit|render|output|round[- ]?trip|map ")
PARSE_RE = re.compile(r"(?i)pars|support|syntax|identifier|keyword|token|recogni[sz]e|allow|accept|clause|statement|type\b|literal|quoted|quoting")


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT / ".cache/sqlglot"), *args], capture_output=True, text=True, check=True).stdout


def used_prs() -> dict[int, str]:
    used = {}
    for f in glob.glob(str(ROOT / "tasks/instances/sqlglot__pr*.json")):
        used[int(re.search(r"pr(\d+)", f).group(1))] = "existing single task"
    for w in json.loads((ROOT / "tasks/rounds/r4_windows.json").read_text())["windows"]:
        for m in w["members"]:
            used.setdefault(m["pr"], f"member of composite window {w['id']}")
    for f in glob.glob(str(ROOT / "tasks/instances/sqlglot__w*.json")):
        for pr in json.loads(Path(f).read_text()).get("member_prs", []):
            used.setdefault(pr, f"member of composite task {Path(f).stem}")
    return used


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--candidates", default=str(ROOT / ".cache/meta/candidates_2026.jsonl"))
    ap.add_argument("--pr-meta", default=str(ROOT / ".cache/meta/prs_2026.jsonl"))
    ap.add_argument("--seed", type=int, default=20261116)
    ap.add_argument("--per-stratum", type=int, default=9)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    cands = [json.loads(l) for l in open(args.candidates)]
    meta = {m["number"]: m for m in map(json.loads, open(args.pr_meta))}
    used = used_prs()
    referenced = set()
    for ent in git("log", "--first-parent", "--since=2026-01-01", "--format=%s%x01%b%x02", "origin/main").split("\x02"):
        subj, _, body = ent.strip().partition("\x01")
        own = re.search(r"\(#(\d+)\)$", subj)
        referenced |= {int(n) for n in re.findall(r"#(\d{4,5})\b", subj + " " + body)} - ({int(own.group(1))} if own else set())
    drops: dict[str, int] = {}
    pool = []

    def drop(reason):
        drops[reason] = drops.get(reason, 0) + 1

    for c in cands:
        subj = c["subject"]
        m = re.match(r"(?i)\s*(fix|feat)(\([^)]*\))?(!)?:", subj)
        if not m:
            drop("not fix/feat"); continue
        if m.group(3):
            drop("breaking marker (!)"); continue
        if re.match(r"(?i)revert", subj):
            drop("revert"); continue
        if c["pr"] in used:
            drop("PR already used: " + used[c["pr"]].split(" sqlglot")[0]); continue
        if c["pr"] in referenced:
            drop("referenced by a later commit"); continue
        n, files = c["src_lines_changed"], len(c["src_files"])
        if n <= 10 and files == 1:
            size = "easy"
        elif n <= 50 and not (files >= 3 and n >= 25):
            size = "mid"
        else:
            drop("size outside easy/mid"); continue
        if ERROR_RE.search(subj):
            drop("main point is an error/crash (other batch)"); continue
        if OTHER_RE.search(subj) or any("/optimizer/" in f or "/executor/" in f or f.endswith(("lineage.py", "schema.py")) for f in c["src_files"]):
            drop("optimizer/executor/lineage/schema"); continue
        d = git("diff", "-U0", c["base_commit"], c["fix_commit"], "--", "tests")
        added = [l[1:] for l in d.splitlines() if l.startswith("+") and not l.startswith("+++") and l[1:].strip() and not l[1:].strip().startswith(("#", "--"))]
        removed = [l for l in d.splitlines() if l.startswith("-") and not l.startswith("---") and l[1:].strip()]
        if removed:
            drop("changes or removes existing test lines"); continue
        if len(added) < 6:
            drop("fewer than 6 added test lines"); continue
        if any(INTERNAL_RE.search(l) for l in added):
            drop("added tests assert internals / logs / exceptions"); continue
        if any("fixtures" in t for t in c["test_files"]):
            drop("fixture-driven test (optimizer-style)"); continue
        gen, par = bool(GEN_RE.search(subj)), bool(PARSE_RE.search(subj))
        writes = sum("write=" in l or "write={" in l for l in added) + sum(l.strip().startswith('"') and '": "' in l for l in added)
        if gen and not par:
            cat = "A2"
        elif par and not gen:
            cat = "A1"
        elif gen and par:
            cat = "A2" if writes >= 2 else "A1"
        else:
            drop("subject matches neither category"); continue
        pm = meta.get(c["pr"], {})
        issue = ISSUE_RE.search(pm.get("body", ""))
        if not issue and len(pm.get("body", "")) < 150:
            drop("no linked issue and PR description under 150 characters"); continue
        scope = (m.group(2) or "()").strip("()").split(",")[0].strip().lower() or Path(c["src_files"][0]).stem
        pool.append({"pr": c["pr"], "subject": subj, "category": cat, "size": size, "month": c["date"][:7], "date": c["date"][:10],
                     "area": scope, "src_files": c["src_files"], "src_lines_changed": n, "test_files": c["test_files"],
                     "test_lines_added": len(added), "linked_issue": int(issue.group(1)) if issue else None,
                     "pr_body_chars": len(pm.get("body", "")), "base_commit": c["base_commit"], "fix_commit": c["fix_commit"]})
    rng = random.Random(args.seed)
    order = []
    for cat in ("A1", "A2"):
        area_count: dict[str, int] = {}
        for size in ("easy", "mid"):
            s = [p for p in pool if p["category"] == cat and p["size"] == size]
            rng.shuffle(s)
            s.sort(key=lambda p: (p["linked_issue"] is None, p["month"] > "2026-06"))
            month_count: dict[str, int] = {}
            taken = 0
            for p in s:
                if area_count.get(p["area"], 0) >= 2 or month_count.get(p["month"], 0) >= 2:
                    continue
                area_count[p["area"]] = area_count.get(p["area"], 0) + 1
                month_count[p["month"]] = month_count.get(p["month"], 0) + 1
                p["draw_rank"] = taken + 1
                order.append(p)
                taken += 1
                if taken >= args.per_stratum:
                    break
    strata = {f"{c}/{s}": sum(1 for p in pool if p["category"] == c and p["size"] == s) for c in ("A1", "A2") for s in ("easy", "mid")}
    args.out.write_text(json.dumps({"seed": args.seed, "candidates_2026": len(cands), "pool_size": len(pool), "pool_by_stratum": strata,
                                    "dropped": drops, "pool": pool, "draw_order": order}, indent=1))
    print(json.dumps({"candidates": len(cands), "pool": len(pool), "strata": strata}))
    print(json.dumps(drops, indent=0))
    for p in order:
        print(f"{p['category']} {p['size']:4} #{p['draw_rank']} PR{p['pr']} {p['date']} lines={p['src_lines_changed']:2} files={len(p['src_files'])} tests+={p['test_lines_added']:2} issue={p['linked_issue']} [{p['area']}] {re.sub(r' *\\(#\\d+\\)$', '', p['subject'])[:78]}")


if __name__ == "__main__":
    main()
