#!/usr/bin/env python3
"""Fetch titles, descriptions and comment counts of merged sqlglot PRs (public data) via the
GitHub search API through the `gh` CLI, month by month, into a local JSONL cache.

Usage: python tasks/fetch_pr_meta.py --out .cache/meta/prs_2026.jsonl [--year 2026] [--kind pr|issue]
"""
import argparse
import calendar
import json
import subprocess
import time


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--year", type=int, default=2026)
    ap.add_argument("--kind", choices=["pr", "issue"], default="pr")
    ap.add_argument("--pause", type=float, default=3.0)
    args = ap.parse_args()
    seen, n_calls = set(), 0
    with open(args.out, "w") as f:
        for month in range(1, 13):
            # half-month windows keep every query under the API's 1000-result cap
            last = calendar.monthrange(args.year, month)[1]
            for lo, hi in ((1, 15), (16, last)):
                rng = f"{args.year}-{month:02d}-{lo:02d}..{args.year}-{month:02d}-{hi:02d}"
                q = (f"repo:tobymao/sqlglot is:pr is:merged merged:{rng}" if args.kind == "pr"
                     else f"repo:tobymao/sqlglot is:issue created:{rng}")
                for page in range(1, 11):
                    p = subprocess.run(["gh", "api", "-X", "GET", "search/issues", "-f", f"q={q}", "-f", "per_page=100",
                                        "-f", f"page={page}"], capture_output=True, text=True)
                    n_calls += 1
                    time.sleep(args.pause)
                    if p.returncode != 0:
                        print("ERROR", rng, page, p.stderr[:200], flush=True)
                        time.sleep(30)
                        break
                    items = json.loads(p.stdout).get("items", [])
                    for it in items:
                        if it["number"] not in seen:
                            seen.add(it["number"])
                            f.write(json.dumps({"number": it["number"], "title": it["title"], "body": it.get("body") or "",
                                                "comments": it.get("comments"), "user": it["user"]["login"],
                                                "closed_at": it.get("closed_at"), "labels": [l["name"] for l in it.get("labels", [])]}) + "\n")
                    if len(items) < 100:
                        break
                print(rng, len(seen), flush=True)
    print("done", len(seen), "items,", n_calls, "calls")


if __name__ == "__main__":
    main()
