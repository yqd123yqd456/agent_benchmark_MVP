#!/usr/bin/env python3
"""Turn a round manifest into the GitHub Actions job matrix (one job per task x model).

Reads tasks/rounds/<manifest>.json and prints the matrix; with GITHUB_OUTPUT set it also writes
`matrix=<json>` and `count=<n>`. Nothing is executed and no key value is read: key presence
comes from HAS_OPENAI_API_KEY / HAS_ANTHROPIC_API_KEY ("true"/"false").

Manifest: {"conditions": {name: litellm_model}, "settings": {...}, "instances": [...],
           "grade_only": [{"instance_id", "condition", "patch"}]}
  * every instance x condition becomes an "agent" job, unless a grade_only entry exists for it;
  * a grade_only entry grades a saved patch (path inside the repository) without calling a model.

Usage: python scripts/actions_plan.py --manifest tasks/rounds/r3_hl10_actions.json --mode run [--only key,key]
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KEY_ENV = {"anthropic": "ANTHROPIC_API_KEY", "openai": "OPENAI_API_KEY"}


def build(manifest: dict, only: set[str]) -> list[dict]:
    s = manifest["settings"]
    grade_only = {(g["instance_id"], g["condition"]): g for g in manifest.get("grade_only", [])}
    rows = []
    for iid in manifest["instances"]:
        for cond, model in manifest["conditions"].items():
            g = grade_only.get((iid, cond))
            rows.append({
                "key": f"{iid}__{cond}", "instance_id": iid, "condition": cond, "model": model,
                "provider": model.split("/", 1)[0], "kind": "grade_only" if g else "agent",
                "patch": g["patch"] if g else "", "budget": s["budget_usd_per_job"],
                "step_limit": s["step_limit"], "wall_time": s["wall_time"],
                "agent_cpus": str(s["agent_cpus"]), "agent_memory": s["agent_memory"],
                "eval_workers": s["eval_workers"], "eval_cpus": str(s["eval_cpus"]), "eval_memory": s["eval_memory"],
            })
    unknown = only - {r["key"] for r in rows}
    if unknown:
        raise SystemExit(f"--only names jobs that are not in the manifest: {sorted(unknown)}")
    return [r for r in rows if not only or r["key"] in only]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", type=Path, required=True)
    ap.add_argument("--mode", choices=["selfcheck", "run"], required=True)
    ap.add_argument("--only", default="", help="comma-separated job keys (<instance>__<condition>); empty = all")
    args = ap.parse_args()
    manifest = json.loads((ROOT / args.manifest).read_text())
    rows = build(manifest, {k.strip() for k in args.only.split(",") if k.strip()})

    problems = []
    for r in rows:
        for f in (f"tasks/instances/{r['instance_id']}.json", f"tasks/prompts/{r['instance_id']}.md",
                  f"hidden/{r['instance_id']}/spec.json"):
            if not (ROOT / f).exists():
                problems.append(f"{r['key']}: {f} is missing at this commit")
        if r["kind"] == "grade_only" and not (ROOT / r["patch"]).is_file():
            problems.append(f"{r['key']}: saved patch {r['patch']} is missing at this commit")
    need = sorted({KEY_ENV.get(r["provider"], r["provider"]) for r in rows if r["kind"] == "agent"})
    keys = {k: os.getenv(f"HAS_{k}", "false") == "true" for k in need}
    if args.mode == "run":
        problems += [f"Actions secret {k} is not set (repository Settings > Secrets and variables > Actions)"
                     for k, ok in keys.items() if not ok]

    agent = [r for r in rows if r["kind"] == "agent"]
    print(f"jobs: {len(rows)} ({len(agent)} agent, {len(rows) - len(agent)} grade-only)")
    for r in rows:
        print(f"  {r['key']:32s} {r['kind']:10s} {r['model']:28s} budget ${r['budget']:.2f}")
    print(f"sum of per-job budgets (upper bound for API spending of this dispatch): ${sum(r['budget'] for r in agent):.2f}")
    print(f"keys (presence only): {keys}")
    for p in problems:
        print(f"PROBLEM: {p}")
    out = os.getenv("GITHUB_OUTPUT")
    if out:
        with open(out, "a") as f:
            f.write(f"matrix={json.dumps({'include': rows})}\ncount={len(rows)}\n")
    if problems or not rows:
        sys.exit(1)


if __name__ == "__main__":
    main()
