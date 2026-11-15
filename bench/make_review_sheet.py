#!/usr/bin/env python3
"""Create a human-review sheet for one round: one row per (model, task) with the automatic
verdict, a comparison of the model patch with the reference patch, and empty label columns.

Labels to fill in (column `human_label`):
  for failures : model_wrong | prompt_ambiguous | test_overstrict | infra
  for resolved : correct_fix | special_cased_examples | unsure
The sheet is how verifier errors are found: `prompt_ambiguous` / `test_overstrict` mean the task
(not the model) is at fault; `special_cased_examples` means the grader accepted a non-fix.

Usage: python bench/make_review_sheet.py <run-id> [--tiers tasks/rounds/r3_instances.json]
"""
import argparse
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def changed_lines(patch: str) -> list[str]:
    return sorted(l[1:].strip() for l in patch.splitlines()
                  if re.match(r"^[+-](?![+-])", l) and l[1:].strip())


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("run_id")
    ap.add_argument("--tiers", type=Path)
    args = ap.parse_args()
    run, res = ROOT / "runs" / args.run_id, ROOT / "results" / args.run_id
    summary = json.loads((run / "summary.json").read_text())
    tiers = json.loads(args.tiers.read_text()) if args.tiers else {}
    out_dir = run / "review"
    out_dir.mkdir(exist_ok=True)
    cols = ["condition", "instance_id", "tier", "attempt", "exit_status", "category", "f2p", "p2p_not_passed", "api_calls",
            "model_changed_lines", "reference_changed_lines", "shared_changed_lines", "identical_to_reference",
            "files_touched", "patch_path", "trajectory_path", "human_label", "labelled_by", "notes"]
    rows = []
    for r in summary["final_rows"]:
        d = res / r["condition"] / f"attempt{r['attempt']}" / r["instance_id"]
        patch = (d / "applied.patch").read_text() if (d / "applied.patch").exists() else ""
        ref = (ROOT / "hidden" / r["instance_id"] / "reference.patch").read_text()
        a, b = changed_lines(patch), changed_lines(ref)
        rows.append({**{k: r.get(k) for k in cols[:9] if k != "tier"}, "tier": tiers.get(r["instance_id"], {}).get("tier", ""),
                     "model_changed_lines": len(a), "reference_changed_lines": len(b),
                     "shared_changed_lines": len(set(a) & set(b)), "identical_to_reference": a == b and bool(a),
                     "files_touched": " ".join(sorted(set(re.findall(r"^\+\+\+ b/(\S+)", patch, flags=re.M)))),
                     "patch_path": str((d / "applied.patch").relative_to(ROOT)),
                     "trajectory_path": f"runs/{args.run_id}/{r['condition']}/attempt{r['attempt']}/{r['instance_id']}/{r['instance_id']}.traj.json",
                     "human_label": "", "labelled_by": "", "notes": ""})
    with open(out_dir / "review_sheet.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    # resolve-rate matrix by tier and condition
    conds = sorted({r["condition"] for r in rows})
    md = ["| tier | " + " | ".join(conds) + " |", "|---|" + "---|" * len(conds)]
    for tier in sorted({r["tier"] for r in rows}, key=lambda t: ["easy", "mid", "hard", ""].index(t) if t in ("easy", "mid", "hard", "") else 9):
        cells = []
        for c in conds:
            rs = [r for r in rows if r["tier"] == tier and r["condition"] == c]
            cells.append(f"{sum(r['category'] == 'resolved' for r in rs)}/{len(rs)}")
        md.append(f"| {tier or '-'} | " + " | ".join(cells) + " |")
    (out_dir / "resolved_by_tier.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))
    print(f"{len(rows)} rows -> {out_dir / 'review_sheet.csv'}")


if __name__ == "__main__":
    main()
