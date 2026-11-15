#!/usr/bin/env python3
"""Print the upstream material used to draft a task prompt: linked issue, PR description, test diff.

Usage: python tasks/source_pack.py --repo-dir .cache/sqlglot --shortlist tasks/rounds/r3_shortlist.json \
           --pr-meta .cache/meta/prs_2026.jsonl --issue-meta .cache/meta/issues_2026.jsonl --pr 8762 [--max 1500]
"""
import argparse
import json
import subprocess


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-dir", required=True)
    ap.add_argument("--shortlist", required=True)
    ap.add_argument("--pr-meta", required=True)
    ap.add_argument("--issue-meta", required=True)
    ap.add_argument("--pr", type=int, nargs="+", required=True)
    ap.add_argument("--max", type=int, default=1500)
    ap.add_argument("--max-test-lines", type=int, default=70)
    args = ap.parse_args()
    short = {k["pr"]: k for k in json.load(open(args.shortlist))["shortlist"]}
    prs = {m["number"]: m for m in map(json.loads, open(args.pr_meta))}
    issues = {m["number"]: m for m in map(json.loads, open(args.issue_meta))}
    for pr in args.pr:
        k = short[pr]
        print(f"\n################ PR #{pr} [{k['tier']}] {k['subject']}\nsrc: {k['src_files']} lines={k['src_lines_changed']}")
        iss = issues.get(k["linked_issue"])
        if iss:
            print(f"--- ISSUE #{iss['number']}: {iss['title']}\n{iss['body'][:args.max]}")
        else:
            print(f"--- ISSUE #{k['linked_issue']}: not in local cache")
        print(f"--- PR DESCRIPTION\n{prs.get(pr, {}).get('body', '')[:args.max]}")
        d = subprocess.run(["git", "-C", args.repo_dir, "diff", "-U0", k["base_commit"], k["fix_commit"], "--", "tests"],
                           capture_output=True, text=True).stdout
        lines = [l for l in d.splitlines() if l.startswith(("+", "@@", "diff"))]
        print(f"--- TEST DIFF ({len(lines)} lines, showing {min(len(lines), args.max_test_lines)})")
        print("\n".join(l[:230] for l in lines[:args.max_test_lines]))


if __name__ == "__main__":
    main()
