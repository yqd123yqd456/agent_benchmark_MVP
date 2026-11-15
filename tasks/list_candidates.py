#!/usr/bin/env python3
"""List candidate fix PRs from a local sqlglot clone (static filter only, no tests run).

A candidate is a first-parent commit on main whose subject ends with "(#NNNN)" and
that changes at least one `sqlglot/**.py` file and at least one file under `tests/`,
and nothing else. Output: one JSON object per line.
"""
import argparse
import json
import re
import subprocess


def git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, check=True).stdout


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-dir", required=True)
    ap.add_argument("--since", default="2026-01-01")
    ap.add_argument("--until", default="")
    ap.add_argument("--ref", default="origin/main")
    args = ap.parse_args()

    date_args = [f"--since={args.since}"] + ([f"--until={args.until}"] if args.until else [])
    log = git(args.repo_dir, "log", "--first-parent", *date_args, "--format=%H\t%P\t%cI\t%s", args.ref)
    for line in log.splitlines():
        sha, parents, date, subject = line.split("\t", 3)
        m = re.search(r"\(#(\d+)\)$", subject)
        if not m or len(parents.split()) != 1:
            continue
        files = git(args.repo_dir, "diff", "--name-only", parents, sha).split("\n")
        files = [f for f in files if f]
        src = [f for f in files if f.startswith("sqlglot/") and f.endswith(".py")]
        tests = [f for f in files if f.startswith("tests/")]
        if not src or not tests or len(src) + len(tests) != len(files):
            continue
        numstat = git(args.repo_dir, "diff", "--numstat", parents, sha, "--", *src).splitlines()
        changed = sum(int(a) + int(d) for a, d, _ in (l.split("\t") for l in numstat) if a != "-")
        print(json.dumps({"pr": int(m.group(1)), "fix_commit": sha, "base_commit": parents, "date": date,
                          "subject": subject, "src_files": src, "test_files": tests,
                          "src_lines_changed": changed}))


if __name__ == "__main__":
    main()
