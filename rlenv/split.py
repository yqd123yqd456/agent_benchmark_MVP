"""A frozen split of the 100 tasks into a policy-training set and a set held out from policy training.

Rules
  * Tasks that share an upstream PR stay together (a composite task and the single-PR task built from
    one of its member PRs are never on different sides).
  * The split is stratified by tier (normal / hard / composite); a group containing a composite task
    counts as composite.
  * Fixed seed; the result is committed as rlenv/splits/policy_split_v1.json and `load_split()` reads
    that file. `python -m rlenv.split --check` fails if the committed file is not what this code produces.

What "held out" means here: held out from policy training. All 100 tasks were used while the
benchmark was developed (prompts, grader and limits were tuned on them), so this is not an unseen
test set. A study that claims generalisation needs tasks built after the policy and reward were fixed.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPLIT_FILE = Path(__file__).resolve().parent / "splits" / "policy_split_v1.json"
SEED, EVAL_SHARE = 20261228, 0.3


def _tier(t: dict) -> str:
    return "composite" if t["kind"] != "single_pr" else ("hard" if t.get("tier") == "hard" else "normal")


def build() -> dict:
    tasks = json.loads((ROOT / "submission" / "tasks" / "manifest.json").read_text(encoding="utf-8"))["tasks"]
    tier = {t["task_id"]: _tier(t) for t in tasks}
    # connected components over shared upstream PRs
    parent = {t["task_id"]: t["task_id"] for t in tasks}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    by_pr: dict[int, str] = {}
    for t in tasks:
        for pr in t["source_prs"]:
            if pr in by_pr:
                parent[find(t["task_id"])] = find(by_pr[pr])
            else:
                by_pr[pr] = t["task_id"]
    groups: dict[str, list[str]] = {}
    for t in tasks:
        groups.setdefault(find(t["task_id"]), []).append(t["task_id"])
    comps = sorted(sorted(g) for g in groups.values())
    stratum = lambda g: "composite" if any(tier[x] == "composite" for x in g) else tier[g[0]]  # noqa: E731
    rng = random.Random(SEED)
    held, train = [], []
    for s in ("normal", "hard", "composite"):
        gs = [g for g in comps if stratum(g) == s]
        rng.shuffle(gs)
        target = round(EVAL_SHARE * sum(len(g) for g in gs))
        n = 0
        for g in gs:
            if n < target:
                held += g
                n += len(g)
            else:
                train += g
    count = lambda ids: {s: sum(tier[i] == s for i in ids) for s in ("normal", "hard", "composite")}  # noqa: E731
    return {
        "name": "policy_split_v1", "seed": SEED, "eval_share_target": EVAL_SHARE,
        "rule": "connected components over shared upstream PRs, stratified by tier, seeded shuffle, first groups up to the target go to held_out",
        "note": "held_out means held out from policy training. All 100 tasks were used during benchmark development; this is not an unseen test set.",
        "counts": {"train": {"total": len(train), **count(train)}, "held_out": {"total": len(held), **count(held)}},
        "groups_with_shared_prs": [g for g in comps if len(g) > 1],
        "train": sorted(train), "held_out": sorted(held)}


def load_split() -> dict:
    return json.loads(SPLIT_FILE.read_text(encoding="utf-8"))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="fail if the committed split differs from what the rule produces")
    a = ap.parse_args()
    new = build()
    if a.check:
        ok = SPLIT_FILE.exists() and load_split() == new
        print("split file matches the rule" if ok else "split file DIFFERS from the rule")
        sys.exit(0 if ok else 1)
    if SPLIT_FILE.exists() and load_split() != new:
        sys.exit(f"{SPLIT_FILE} exists and differs; a frozen split is not regenerated. Create a new version instead.")
    SPLIT_FILE.parent.mkdir(parents=True, exist_ok=True)
    SPLIT_FILE.write_text(json.dumps(new, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(new["counts"]), len(new["groups_with_shared_prs"]), "shared-PR groups")


if __name__ == "__main__":
    main()
