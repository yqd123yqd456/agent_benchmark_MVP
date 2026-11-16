#!/usr/bin/env python3
"""Shortlist composite ("multi-issue") tasks: windows of consecutive merged PRs on main.

A window is k consecutive first-parent commits. Start state = parent of the first commit,
reference = state after the last commit, hidden tests = all test changes of the window, prompt =
one statement per PR. A window is anchored on a hard-tier PR and every member must
  * be a src+tests-only fix/feat PR with at most `--max-lines` changed source lines,
  * not be referenced by a later commit (follow-up fix or revert),
  * not assert internals in its added tests (`.args[`, `assertIsInstance`, `.find(` ...),
  * not be a development task or part of an earlier window.
Window sizes cycle through --sizes; at most --per-area anchors per source area. Deterministic.

Usage: python tasks/select_windows.py --repo-dir .cache/sqlglot --candidates .cache/meta/candidates_2026.jsonl \
          --pr-meta .cache/meta/prs_2026.jsonl --exclude <dev PRs> --n 20 --out tasks/rounds/r4_windows.json
"""
import argparse
import json
import random
import re
import subprocess
from pathlib import Path

INTERNAL_RE = re.compile(r"\.args\[|\.args\.get|assertIsInstance|assertIsNone|\.find\(|\.find_all\(")
ISSUE_RE = re.compile(r"(?i)\b(?:fix(?:es|ed)?|close[sd]?|resolve[sd]?)\s+(?:https://github\.com/tobymao/sqlglot/issues/|#)(\d+)")


def git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, check=True).stdout


def intent(subject: str, src_files: list[str]) -> str:
    s = subject.lower()
    if "optimizer" in s or any("/optimizer/" in f for f in src_files):
        return "optimizer"
    if "executor" in s or "lineage" in s or "schema" in s:
        return "engine_other"
    if re.search(r"transpil|preserve|semantic|-> |to duckdb|from ", s):
        return "transpile_semantics"
    if re.search(r"pars|support|syntax|allow|clause|statement", s):
        return "syntax_support"
    if re.search(r"crash|error|raise|keyerror|attributeerror", s):
        return "crash_fix"
    return "dialect_fix"


def is_hard(n_lines: int, n_files: int) -> bool:
    return n_lines <= 150 and (n_lines >= 51 or (n_files >= 3 and n_lines >= 25))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo-dir", required=True)
    ap.add_argument("--candidates", required=True)
    ap.add_argument("--pr-meta", required=True)
    ap.add_argument("--exclude", nargs="*", type=int, default=[])
    ap.add_argument("--n", type=int, default=20)
    ap.add_argument("--sizes", nargs="+", type=int, default=[2, 3, 4])
    ap.add_argument("--per-area", type=int, default=2)
    ap.add_argument("--max-lines", type=int, default=150)
    ap.add_argument("--relaxed-members", action="store_true",
                    help="non-anchor members may assert internals / add few test lines (the prompt then has to "
                         "state the interface); needed to find long windows")
    ap.add_argument("--seed", type=int, default=20261116)
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()

    cands = {c["fix_commit"]: c for c in map(json.loads, open(args.candidates))}
    meta = {m["number"]: m for m in map(json.loads, open(args.pr_meta))}
    order = git(args.repo_dir, "log", "--first-parent", "--reverse", "--since=2026-01-01", "--format=%H", "origin/main").split()
    referenced = set()
    for ent in git(args.repo_dir, "log", "--first-parent", "--since=2026-01-01", "--format=%s%x01%b%x02", "origin/main").split("\x02"):
        subj, _, body = ent.strip().partition("\x01")
        own = re.search(r"\(#(\d+)\)$", subj)
        referenced |= {int(n) for n in re.findall(r"#(\d{4,5})\b", subj + " " + body)} - ({int(own.group(1))} if own else set())

    ok_cache: dict[str, bool] = {}

    def member_ok(sha: str, strict: bool = True) -> bool:
        if not strict:
            c = cands.get(sha)
            return bool(c) and bool(re.match(r"(?i)\s*(fix|feat)", c["subject"])) and c["pr"] not in referenced \
                and c["pr"] not in args.exclude and c["src_lines_changed"] <= args.max_lines
        if sha not in ok_cache:
            c = cands.get(sha)
            good = bool(c) and bool(re.match(r"(?i)\s*(fix|feat)", c["subject"])) and c["pr"] not in referenced \
                and c["pr"] not in args.exclude and c["src_lines_changed"] <= args.max_lines
            if good:
                d = git(args.repo_dir, "diff", "-U0", c["base_commit"], c["fix_commit"], "--", "tests")
                added = [l[1:] for l in d.splitlines() if l.startswith("+") and not l.startswith("+++")]
                good = len([l for l in added if l.strip()]) >= 3 and not any(INTERNAL_RE.search(l) for l in added)
            ok_cache[sha] = good
        return ok_cache[sha]

    anchors = [i for i, sha in enumerate(order) if sha in cands and member_ok(sha)
               and is_hard(cands[sha]["src_lines_changed"], len(cands[sha]["src_files"]))
               and not re.match(r"^[^:]*!:", cands[sha]["subject"])]
    rng = random.Random(args.seed)
    rng.shuffle(anchors)
    used: set[str] = set()
    per_area: dict[str, int] = {}
    per_intent: dict[str, int] = {}
    windows = []
    for i in anchors:
        k = args.sizes[len(windows) % len(args.sizes)]
        # try every placement of the anchor inside a window of k consecutive commits
        placed = None
        for start in range(i - k + 1, i + 1):
            if start < 0 or start + k > len(order):
                continue
            shas = order[start:start + k]
            if all(member_ok(s, strict=not args.relaxed_members or s == order[i]) and s not in used for s in shas):
                placed = shas
                break
        if not placed:
            continue
        a = cands[order[i]]
        area, it = Path(a["src_files"][0]).stem, intent(a["subject"], a["src_files"])
        if per_area.get(area, 0) >= args.per_area or per_intent.get(it, 0) >= max(3, args.n // 3):
            continue
        per_area[area] = per_area.get(area, 0) + 1
        per_intent[it] = per_intent.get(it, 0) + 1
        used.update(placed)
        members = []
        for s in placed:
            c = cands[s]
            iss = ISSUE_RE.search(meta.get(c["pr"], {}).get("body", ""))
            members.append({"pr": c["pr"], "subject": c["subject"], "fix_commit": s, "base_commit": c["base_commit"],
                            "src_files": c["src_files"], "src_lines_changed": c["src_lines_changed"],
                            "intent": intent(c["subject"], c["src_files"]), "linked_issue": int(iss.group(1)) if iss else None,
                            "is_anchor": s == order[i], "breaking_marker": bool(re.match(r"^[^:]*!:", c["subject"]))})
        windows.append({"id": f"sqlglot__w{members[0]['pr']}_{members[-1]['pr']}", "size": k, "date": a["date"][:10],
                        "anchor_pr": a["pr"], "anchor_intent": it, "anchor_area": area,
                        "src_lines_total": sum(m["src_lines_changed"] for m in members), "members": members})
        if len(windows) >= args.n:
            break
    print(json.dumps({"hard_anchors": len(anchors), "windows": len(windows), "per_intent": per_intent}))
    for w in windows:
        print(f"{w['id']:26} k={w['size']} {w['date']} lines={w['src_lines_total']:3} anchor={w['anchor_intent']:19} | "
              + " ; ".join(f"#{m['pr']}{'*' if m['is_anchor'] else ''} {m['subject'][:44]}" for m in w["members"]))
    if args.out:
        args.out.write_text(json.dumps({"args": {k: str(v) for k, v in vars(args).items()}, "windows": windows}, indent=1))


if __name__ == "__main__":
    main()
