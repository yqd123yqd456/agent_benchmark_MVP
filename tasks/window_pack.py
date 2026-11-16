#!/usr/bin/env python3
"""Print the upstream material for every PR of one composite task: linked issue, PR description,
added test lines. Used to draft the multi-part prompt.

Usage: python tasks/window_pack.py --id sqlglot__w7108_7115 [--max 1400] [--max-test-lines 60]
"""
import argparse
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--id", required=True)
    ap.add_argument("--windows", default=str(ROOT / "tasks/rounds/r4_windows.json"))
    ap.add_argument("--repo-dir", default=str(ROOT / ".cache/sqlglot"))
    ap.add_argument("--pr-meta", default=str(ROOT / ".cache/meta/prs_2026.jsonl"))
    ap.add_argument("--issue-meta", default=str(ROOT / ".cache/meta/issues_2026.jsonl"))
    ap.add_argument("--max", type=int, default=1400)
    ap.add_argument("--max-test-lines", type=int, default=60)
    args = ap.parse_args()
    w = next(x for x in json.load(open(args.windows))["windows"] if x["id"] == args.id)
    prs = {m["number"]: m for m in map(json.loads, open(args.pr_meta))}
    issues = {m["number"]: m for m in map(json.loads, open(args.issue_meta))}
    print(f"COMPOSITE TASK {w['id']}: {w['size']} consecutive PRs, start state = code before PR #{w['members'][0]['pr']}")
    for n, m in enumerate(w["members"], 1):
        print(f"\n################ PART {n}: PR #{m['pr']} {m['subject']}")
        print(f"breaking-change marker: {m['breaking_marker']}; source lines changed: {m['src_lines_changed']}")
        iss = issues.get(m["linked_issue"])
        if iss:
            print(f"--- ISSUE #{iss['number']}: {iss['title']}\n{iss['body'][:args.max]}")
        print(f"--- PR DESCRIPTION\n{prs.get(m['pr'], {}).get('body', '')[:args.max]}")
        d = subprocess.run(["git", "-C", args.repo_dir, "diff", "-U0", m["base_commit"], m["fix_commit"], "--", "tests"],
                           capture_output=True, text=True).stdout
        lines = [l for l in d.splitlines() if l.startswith(("+", "-", "@@", "diff")) and not l.startswith(("+++", "---"))]
        print(f"--- TEST DIFF ({len(lines)} lines, showing {min(len(lines), args.max_test_lines)}; '-' lines are old expectations that the PR changed)")
        print("\n".join(l[:260] for l in lines[:args.max_test_lines]))


if __name__ == "__main__":
    main()
