#!/usr/bin/env python3
"""Shortlist candidate PRs per difficulty tier for a development round (deterministic).

Filters (all computed from public upstream data, before any model is run):
  * subject is `fix`/`feat` and has no `!` (upstream's marker for an intentional behaviour change)
  * the PR only ADDS test lines (no existing test line removed or modified) and adds >= 6 of them,
    so that a prompt showing at most 2 examples leaves hidden variants
  * no later commit references the PR number (follow-up fixes / reverts), and it is not a revert
  * not already used as a development task
Tiers by size of the reference change under sqlglot/:
  hard: 51-150 changed lines, or >= 3 files with >= 25 lines
  easy: <= 10 lines in 1 file
  mid:  everything else up to 50 lines
Ranking inside a tier: PRs whose description links an issue first, then a seeded shuffle;
at most `--per-area` PRs per area (first source file's stem) per tier.

Usage: python tasks/select_round.py --repo-dir .cache/sqlglot --candidates cands.jsonl \
           --pr-meta .cache/meta/prs_2026.jsonl --exclude 9088 8007 6665 7631 8389 --per-tier 8
"""
import argparse
import json
import random
import re
import subprocess
from pathlib import Path

ISSUE_RE = re.compile(r"(?i)\b(?:fix(?:es|ed)?|close[sd]?|resolve[sd]?)\s+(?:https://github\.com/tobymao/sqlglot/issues/|#)(\d+)")


def git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, check=True).stdout


def tier(n_lines: int, n_files: int) -> str | None:
    if n_lines > 150:
        return None
    if n_lines >= 51 or (n_files >= 3 and n_lines >= 25):
        return "hard"
    if n_lines <= 10 and n_files == 1:
        return "easy"
    return "mid"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo-dir", required=True)
    ap.add_argument("--candidates", required=True)
    ap.add_argument("--pr-meta", required=True)
    ap.add_argument("--exclude", nargs="*", type=int, default=[])
    ap.add_argument("--per-tier", type=int, default=8)
    ap.add_argument("--per-area", type=int, default=2)
    ap.add_argument("--min-test-lines", type=int, default=6)
    ap.add_argument("--seed", type=int, default=20261115)
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()

    cands = [json.loads(l) for l in open(args.candidates)]
    meta = {m["number"]: m for m in map(json.loads, open(args.pr_meta))}
    # PR numbers mentioned by any OTHER 2026 commit (follow-ups, reverts)
    referenced = set()
    for ent in git(args.repo_dir, "log", "--first-parent", "--since=2026-01-01", "--format=%s%x01%b%x02", "origin/main").split("\x02"):
        subj, _, body = ent.strip().partition("\x01")
        own = re.search(r"\(#(\d+)\)$", subj)
        nums = {int(n) for n in re.findall(r"#(\d{4,5})\b", subj + " " + body)}
        referenced |= nums - ({int(own.group(1))} if own else set())

    stats = {"candidates": len(cands)}
    kept = []
    for c in cands:
        m = re.match(r"(?i)\s*(fix|feat)(\([^)]*\))?(!)?:", c["subject"])
        if not m or m.group(3) or c["pr"] in args.exclude or c["pr"] in referenced:
            continue
        t = tier(c["src_lines_changed"], len(c["src_files"]))
        if not t:
            continue
        d = git(args.repo_dir, "diff", "-U0", c["base_commit"], c["fix_commit"], "--", "tests")
        removed = sum(1 for l in d.splitlines() if l.startswith("-") and not l.startswith("---") and l[1:].strip())
        added = sum(1 for l in d.splitlines() if l.startswith("+") and not l.startswith("+++") and l[1:].strip()
                    and not l[1:].strip().startswith(("#", "--")))
        if removed or added < args.min_test_lines:
            continue
        pm = meta.get(c["pr"], {})
        issue = ISSUE_RE.search(pm.get("body", ""))
        kept.append({**c, "tier": t, "kind": m.group(1).lower(), "test_lines_added": added,
                     "area": Path(c["src_files"][0]).stem, "pr_body_chars": len(pm.get("body", "")),
                     "linked_issue": int(issue.group(1)) if issue else None, "has_pr_meta": bool(pm)})
    stats["after_filters"] = len(kept)
    rng = random.Random(args.seed)
    shortlist = []
    for t in ("easy", "mid", "hard"):
        pool = [k for k in kept if k["tier"] == t]
        stats[f"pool_{t}"] = len(pool)
        stats[f"pool_{t}_with_issue"] = sum(1 for k in pool if k["linked_issue"])
        rng.shuffle(pool)
        pool.sort(key=lambda k: (k["linked_issue"] is None, k["pr_body_chars"] < 200))  # stable sort keeps the shuffle
        per_area, per_month, n = {}, {}, 0
        for k in pool:
            month = k["date"][:7]
            if per_area.get(k["area"], 0) >= args.per_area or per_month.get(month, 0) >= 3:
                continue
            per_area[k["area"]] = per_area.get(k["area"], 0) + 1
            per_month[month] = per_month.get(month, 0) + 1
            shortlist.append(k)
            n += 1
            if n >= args.per_tier:
                break
    print(json.dumps(stats))
    for k in shortlist:
        print(f"{k['tier']:5} #{k['pr']} {k['date'][:10]} {k['kind']:4} lines={k['src_lines_changed']:3} files={len(k['src_files'])} "
              f"tests+={k['test_lines_added']:3} issue={k['linked_issue']} | {k['subject'][:70]}")
    if args.out:
        args.out.write_text(json.dumps({"stats": stats, "args": {k: str(v) for k, v in vars(args).items()},
                                        "shortlist": shortlist}, indent=1))


if __name__ == "__main__":
    main()
