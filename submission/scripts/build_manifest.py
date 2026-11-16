#!/usr/bin/env python3
"""Build the final task manifest from the declarative selection rules.

Input : submission/tasks/selection_rules.json (groups, exclusions, pending slots)
        tasks/instances, tasks/prompts, hidden/ (task material; read, never modified)
        submission/results/all_records.csv (optional; only to count development exposure)
Output: submission/tasks/manifest.json  - exactly `target_size` slots (complete tasks + pending slots),
                                          plus reserve / excluded tasks and the PR overlap table
        submission/tasks/manifest.md    - the same as a readable table

A task is `complete` only if every file below exists and its recorded validation is clean.
Pending slots stay `pending`; the script exits with code 1 while the manifest is not 100 complete tasks.

Usage: python submission/scripts/build_manifest.py
"""
from __future__ import annotations

import csv
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SUB = ROOT / "submission"
UPSTREAM = "https://github.com/tobymao/sqlglot"
REQ_FILE = {"sqlglot-bench-base:py312": "environment/requirements.txt",
            "sqlglot-bench-base:py312-legacy": "environment/requirements-legacy.txt"}


def sha256(path: Path) -> str | None:
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else None


def load_ids(group: dict) -> list[str]:
    if "ids" in group:
        return list(group["ids"])
    return (ROOT / group["ids_from"]).read_text().split()


def tiers(group: dict) -> dict[str, str]:
    if "tier_from" not in group:
        return {}
    data = json.loads((ROOT / group["tier_from"]).read_text())
    rows = data.get("instances") or data.get("tasks") or []  # Actions manifests / clean50 batch files
    return {i.get("id") or i.get("instance_id"): i.get("tier") or i.get("size_label", "") for i in rows}


def describe(iid: str) -> dict:
    """Static facts and completeness of one task, read from the committed task material."""
    inst_path = ROOT / "tasks" / "instances" / f"{iid}.json"
    prompt = ROOT / "tasks" / "prompts" / f"{iid}.md"
    hidden = ROOT / "hidden" / iid
    problems, warnings = [], []
    if not inst_path.exists():
        return {"task_id": iid, "completeness": "incomplete", "problems": ["no instance file"]}
    inst = json.loads(inst_path.read_text(encoding="utf-8"))
    spec = json.loads((hidden / "spec.json").read_text()) if (hidden / "spec.json").exists() else {}
    val = spec.get("validation", {})
    if not prompt.exists() or not prompt.read_text(encoding="utf-8").strip():
        problems.append("no prompt file")
    elif prompt.read_text(encoding="utf-8").strip() != (inst.get("problem_statement") or "").strip():
        problems.append("prompt file differs from the instance problem_statement")
    for name in ("spec.json", "tests.tar", "reference.patch"):
        if not (hidden / name).exists():
            problems.append(f"hidden/{name} missing")
    if spec:
        if not spec.get("FAIL_TO_PASS"):
            problems.append("empty FAIL_TO_PASS")
        if not val.get("valid"):
            problems.append("validation not marked valid")
        if not val.get("reference_clean"):
            # Recorded flag, e.g. a whole test file fails at collection on the base state. Kept as a warning:
            # the task stays usable, but its per-test partial score is not meaningful.
            warnings.append("validation recorded reference_clean=false: " + ", ".join(spec.get("reference_not_passing", [])[:3]))
    if not inst.get("base_commit"):
        problems.append("no base commit")
    prs = inst.get("member_prs") or ([inst["pr_number"]] if inst.get("pr_number") else [])
    runs = Counter((s["state"], s["pytest_exit_code"]) for s in val.get("summary", []))
    base_image = inst.get("base_image")
    return {
        "task_id": iid,
        "kind": "composite" if len(prs) > 1 else "single_pr",
        "source_prs": prs,
        "source_urls": [f"{UPSTREAM}/pull/{p}" for p in prs],
        "n_member_prs": len(prs),
        "subject": inst.get("pr_subject"),
        "base_sha": inst.get("base_commit"),
        "reference_sha": inst.get("fix_commit"),
        "task_version": spec.get("task_version", inst.get("task_version", 1)),
        "prompt_version": inst.get("prompt_version", 1),
        "prompt_origin": inst.get("prompt_status"),
        "prompt_file": f"tasks/prompts/{iid}.md",
        "prompt_sha256": sha256(prompt),
        "starting_state": "source snapshot of base_sha in /testbed, re-initialised as a one-commit git repository",
        "environment": {
            "task_image": inst.get("image_name"),
            "base_image": base_image,
            "build": ["environment/Dockerfile.base", "environment/Dockerfile.task", REQ_FILE.get(base_image, "")],
            "requirements_sha256": sha256(ROOT / REQ_FILE.get(base_image, "_")),
            "image_id_at_validation": spec.get("image_id"),
            "image_note": "images are built locally from the pinned files; image_id is the local id recorded at validation, not a registry digest",
        },
        "evaluator_material": {
            "spec": f"hidden/{iid}/spec.json", "spec_sha256": sha256(hidden / "spec.json"),
            "tests": f"hidden/{iid}/tests.tar", "tests_sha256": sha256(hidden / "tests.tar"),
            "reference_patch": f"hidden/{iid}/reference.patch", "reference_patch_sha256": sha256(hidden / "reference.patch"),
            "n_fail_to_pass": len(spec.get("FAIL_TO_PASS", [])), "n_pass_to_pass": len(spec.get("PASS_TO_PASS", [])),
            "known_failures": len(spec.get("known_failures") or []),
        },
        "validation_evidence": {
            "dir": f"hidden/{iid}/validation",
            "base_runs_failing": runs.get(("base", 1), 0), "reference_runs_passing": runs.get(("reference", 0), 0),
            "valid": bool(val.get("valid")), "reference_clean": bool(val.get("reference_clean")),
            "leak_check": val.get("leak_check"),
        },
        "size": inst.get("strata", {}),
        "completeness": "incomplete" if problems else "complete",
        "problems": problems,
        "warnings": warnings,
    }


def exposure_counts() -> dict[str, dict]:
    path = SUB / "results" / "all_records.csv"
    out: dict[str, dict] = defaultdict(lambda: {"recorded_model_runs": 0, "by_condition": Counter()})
    if path.exists():
        for r in csv.DictReader(open(path, encoding="utf-8")):
            e = out[r["instance_id"]]
            e["recorded_model_runs"] += 1
            e["by_condition"][r["condition"]] += 1
    return {k: {"recorded_model_runs": v["recorded_model_runs"], "by_condition": dict(sorted(v["by_condition"].items()))}
            for k, v in out.items()}


def main() -> int:
    rules = json.loads((SUB / "tasks" / "selection_rules.json").read_text())
    all_ids = sorted(p.stem for p in (ROOT / "tasks" / "instances").glob("*.json"))
    facts = {i: describe(i) for i in all_ids}
    exposure = exposure_counts()

    pr_tasks = defaultdict(list)
    for i, f in facts.items():
        for p in f.get("source_prs", []):
            pr_tasks[p].append(i)
    overlaps = {str(p): t for p, t in sorted(pr_tasks.items()) if len(t) > 1}

    group_of, seen_twice = {}, []
    for g in rules["groups"]:
        tier = tiers(g)
        for i in load_ids(g):
            if i in group_of:
                seen_twice.append(i)
            group_of[i] = (g, tier.get(i, g.get("tier", "")))

    included_composites = {i for i, (g, _) in group_of.items()
                           if g["include"] and g["category"] == "composite" and i not in rules["explicit_exclusions"]}
    selected, reserve, excluded = [], [], []
    for i in all_ids:
        f = dict(facts[i])
        g, tier = group_of.get(i, (None, ""))
        f["group"] = g["group"] if g else None
        f["tier"] = tier
        f["development_exposure"] = {"note": g["development_exposure"] if g else "not selected",
                                     **exposure.get(i, {"recorded_model_runs": 0, "by_condition": {}})}
        f["overlaps_with"] = sorted({t for p in f.get("source_prs", []) for t in pr_tasks[p]} - {i})
        if i in rules["explicit_exclusions"]:
            f.update(selection="excluded", selection_reason=rules["explicit_exclusions"][i])
            excluded.append(f)
        elif g is None:
            f.update(selection="excluded", selection_reason="not in any selection group")
            excluded.append(f)
        elif f["completeness"] != "complete":
            f.update(selection="excluded", selection_reason="incomplete: " + "; ".join(f["problems"]))
            excluded.append(f)
        elif not g["include"]:
            f.update(selection="reserve", selection_reason=g["selection_reason"])
            reserve.append(f)
        elif (rules["overlap_policy"].get("mode", "exclude") == "exclude" and f["kind"] == "single_pr"
              and set(f["overlaps_with"]) & included_composites):
            f.update(selection="reserve", selection_reason="excluded by the overlap policy: its PR is a member of "
                     + ", ".join(sorted(set(f["overlaps_with"]) & included_composites)))
            reserve.append(f)
        else:
            f.update(selection="selected", selection_reason=g["selection_reason"])
            selected.append(f)

    pending = []
    for slot in rules["pending_slots"]:
        for n in range(1, slot["count"] + 1):
            pending.append({"task_id": f"{slot['prefix']}_{n:02d}", "kind": slot["category"], "group": slot["prefix"],
                            "tier": slot["tier"], "completeness": "pending", "selection": "pending",
                            "selection_reason": slot["note"], "owner": slot["owner"]})
    selected.sort(key=lambda f: (f["group"], f["task_id"]))
    tasks = selected + pending
    counts = {
        "target": rules["target_size"], "slots": len(tasks), "complete": len(selected), "pending": len(pending),
        "reserve_complete_not_selected": len(reserve), "excluded": len(excluded),
        "instance_files_seen": len(all_ids),
        "selected_by_group": dict(Counter(f["group"] for f in selected)),
        "selected_by_kind": dict(Counter(f["kind"] for f in selected)),
    }
    problems = []
    if len(tasks) != rules["target_size"]:
        problems.append(f"manifest has {len(tasks)} slots, target is {rules['target_size']}")
    if seen_twice:
        problems.append(f"task ids listed in more than one group: {sorted(set(seen_twice))}")
    if len({f['task_id'] for f in tasks}) != len(tasks):
        problems.append("duplicate task ids in the manifest")
    chosen = {f["task_id"] for f in selected}
    dup_pr = {p: sorted(set(t) & chosen) for p, t in overlaps.items() if len(set(t) & chosen) > 1}
    disclose = rules["overlap_policy"].get("mode", "exclude") == "disclose"
    if dup_pr and not disclose:
        problems.append(f"selected tasks share upstream PRs: {dup_pr}")
    for f in selected:  # flag both sides of a disclosed overlap
        f["overlaps_with_selected"] = sorted(set(f["overlaps_with"]) & chosen)
    manifest = {
        "status": rules["status"],
        "frozen": False,
        "upstream_repository": UPSTREAM,
        "selection_rules": "submission/tasks/selection_rules.json",
        "overlap_policy": rules["overlap_policy"],
        "counts": counts,
        "consistency_problems": problems,
        "disclosed_overlaps": {"note": "pairs of selected tasks backed by the same upstream PR; not independent samples",
                               "by_pr": dup_pr if disclose else {}},
        "tasks": tasks,
        "reserve": sorted(reserve, key=lambda f: f["task_id"]),
        "excluded": sorted(excluded, key=lambda f: f["task_id"]),
        "pr_overlaps_among_all_instances": overlaps,
        "history": "see submission/tasks/HISTORY.md for how the set was formed and changed",
    }
    (SUB / "tasks" / "manifest.json").write_text(json.dumps(manifest, indent=1) + "\n", encoding="utf-8", newline="\n")

    md = ["# Task manifest (generated by submission/scripts/build_manifest.py; do not edit)", "",
          f"Status: **{rules['status']}**. Slots: {counts['slots']} / {counts['target']}; complete: {counts['complete']}; "
          f"pending: {counts['pending']}; reserve: {counts['reserve_complete_not_selected']}; excluded: {counts['excluded']}.", "",
          "| # | task | kind | PRs | group | tier | F2P | task v | prompt v | prior model runs | status |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for n, f in enumerate(tasks, 1):
        if f["selection"] == "pending":
            md.append(f"| {n} | `{f['task_id']}` | {f['kind']} | | {f['group']} | {f['tier']} | | | | | pending |")
        else:
            md.append(f"| {n} | `{f['task_id']}` | {f['kind']} | {' '.join('#%d' % p for p in f['source_prs'])} | {f['group']} | {f['tier']} | "
                      f"{f['evaluator_material']['n_fail_to_pass']} | {f['task_version']} | {f['prompt_version']} | "
                      f"{f['development_exposure']['recorded_model_runs']} | complete |")
    md += ["", "## Complete but not selected (reserve)", "", "| task | PRs | reason |", "|---|---|---|"]
    md += [f"| `{f['task_id']}` | {' '.join('#%d' % p for p in f['source_prs'])} | {f['selection_reason']} |" for f in manifest["reserve"]]
    md += ["", "## Excluded", "", "| task | reason |", "|---|---|"]
    md += [f"| `{f['task_id']}` | {f['selection_reason']} |" for f in manifest["excluded"]]
    md += ["", "## Upstream PRs used by more than one task instance", "", "| PR | tasks |", "|---|---|"]
    md += [f"| #{p} | {', '.join('`%s`' % t for t in ts)} |" for p, ts in overlaps.items()]
    (SUB / "tasks" / "manifest.md").write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")

    print(json.dumps(counts, indent=1))
    for p in problems:
        print("PROBLEM:", p)
    done = counts["complete"] == rules["target_size"] and not problems
    print("manifest complete" if done else f"manifest NOT complete: {counts['pending']} pending slot(s)")
    return 0 if done else 1


if __name__ == "__main__":
    sys.exit(main())
