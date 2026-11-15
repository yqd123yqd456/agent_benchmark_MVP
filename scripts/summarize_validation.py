#!/usr/bin/env python3
"""Print a Markdown summary of task validation and grader self-check results.

Usage: python scripts/summarize_validation.py [--selfcheck-dir validation/cloud/selfcheck]
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--selfcheck-dir", type=Path, default=ROOT / "validation" / "cloud" / "selfcheck")
    args = ap.parse_args()
    print("| Task | Fix date | Base image | Src files / lines | F2P | P2P | Ref. failures | Flaky | Build s | "
          "Full-suite s (base, base, ref, ref) | Self-check |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for inst in sorted((ROOT / "tasks" / "instances").glob("*.json")):
        t = json.loads(inst.read_text())
        s = json.loads((ROOT / "hidden" / t["instance_id"] / "spec.json").read_text())
        sc_path = args.selfcheck_dir / t["instance_id"] / "selfcheck_summary.json"
        sc = json.loads(sc_path.read_text()) if sc_path.exists() else None
        durs = ", ".join(f"{r['duration_s']:.0f}" for r in s["validation"]["summary"])
        check = f"{sc['cases'] - sc['failed']}/{sc['cases']}" if sc else "not run"
        print(f"| {t['instance_id']} | {t['fix_commit_date'][:10]} | {t['base_image'].split(':')[1]} | "
              f"{len(t['strata']['src_files'])} / {t['strata']['src_lines_changed']} | {len(s['FAIL_TO_PASS'])} | "
              f"{len(s['PASS_TO_PASS'])} | {len(s['reference_not_passing'])} | {len(s['flaky_excluded'])} | "
              f"{s['timings']['image_build_s']} | {durs} | {check} |")


if __name__ == "__main__":
    main()
