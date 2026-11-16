#!/usr/bin/env python3
"""Finalize clean50-A tasks: run the per-task entry checks, update instance files and the manifest.

Entry checks per task (all must hold, otherwise the task is reported and not added):
  * built with 2 base + 2 reference runs under the current grader; valid; reference clean;
    no unstable test; no collection error in any validation run
  * FAIL_TO_PASS tests all live in the test files the PR changed (no inflation by import failure)
  * image leak check from the build (one git commit, sqlglot imported from /testbed, no pip copy)
  * every example quoted in the prompt verified by execution (bug examples fail on the start state
    and hold with the reference; `holds_on_base` examples hold on both)
  * an empty patch is not accepted (grader category `empty_patch`; target tests fail on the start state)

Usage: python tasks/clean50_a_finalize.py --ids sqlglot__pr7597 ...
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "eval"))
import evaluate as ev  # noqa: E402

MANIFEST = ROOT / "tasks/rounds/clean50_a.json"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", nargs="+", required=True)
    args = ap.parse_args()
    pool = {p["pr"]: p for p in json.loads((ROOT / "tasks/rounds/clean50_a_pool.json").read_text())["pool"]}
    man = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {
        "batch": "clean50_a", "description": "clean50 expansion batch A: 20 single-PR easy/mid development tasks "
        "(A1 parsing/syntax/identifiers/type names, A2 SQL generation and cross-dialect transpilation). "
        "Development tasks, not a held-out benchmark.",
        "seed": 20261116, "grader_version": ev.EVAL_VERSION, "task_python": "3.12.16 (python:3.12-bookworm, digest pinned in environment/Dockerfile.base)",
        "requirements": {"sqlglot-bench-base:py312": "environment/requirements.txt", "sqlglot-bench-base:py312-legacy": "environment/requirements-legacy.txt"},
        "size_rule": "easy: <=10 changed source lines in 1 file; mid: <=50 lines, excluding >=3 files with >=25 lines (labels of change size, not measured difficulty)",
        "tasks": []}
    done = {t["instance_id"] for t in man["tasks"]}
    for iid in args.ids:
        pr = int(iid.split("pr")[1])
        problems = []
        spec = json.loads((ROOT / "hidden" / iid / "spec.json").read_text())
        task = json.loads((ROOT / "tasks/instances" / f"{iid}.json").read_text())
        v = spec["validation"]
        runs = v["summary"]
        if not (v["valid"] and v.get("base_runs", 1) >= 2 and v["runs_per_state"] >= 2 and v.get("eval_version") == ev.EVAL_VERSION):
            problems.append("validation incomplete or not under the current grader")
        if spec["reference_not_passing"] or spec["flaky_excluded"]:
            problems.append("reference failures or unstable tests")
        for state in ("base", "reference"):
            for i in (1, 2):
                res = json.loads((ROOT / "hidden" / iid / "validation" / f"{state}_run{i}" / "test_results.json").read_text())
                if any(t.startswith("::") for t in res):
                    problems.append(f"collection error in {state}_run{i}")
        changed_modules = {f[:-3].replace("/", ".") for f in spec["hidden_test_files"] if f.endswith(".py")}
        outside = [t for t in spec["FAIL_TO_PASS"] if t.split("::")[0].rsplit(".", 1)[0] not in changed_modules]
        if outside:
            problems.append(f"FAIL_TO_PASS outside the changed test files: {outside[:3]}")
        leak = v["leak_check"]
        if leak != {"git_commits_in_image": 1, "dirty_files": 0, "sqlglot_imported_from": "/testbed/sqlglot/__init__.py", "pip_sqlglot_packages": 0}:
            problems.append(f"image leak check: {leak}")
        p = subprocess.run([sys.executable, str(ROOT / "tasks/verify_prompt_examples.py"), "--instance-id", iid], capture_output=True, text=True)
        checks = json.loads((ROOT / "hidden" / iid / "prompt_examples_check.json").read_text())
        if p.returncode != 0 or not all(c["ok"] for c in checks):
            problems.append("prompt example check failed: " + p.stdout[-300:])
        empty = ev.evaluate(iid, "", ROOT / "validation/clean50_a/empty_patch" / iid, ROOT / "hidden")
        base_fail = all(r["counts"].get("failed", 0) + r["counts"].get("error", 0) > 0 for r in runs if r["state"] == "base")
        if empty["resolved"] or empty["category"] != ev.EMPTY_PATCH or not base_fail:
            problems.append("empty patch not rejected")
        if problems:
            print(f"NOT ADDED {iid}: {problems}")
            continue
        q = pool[pr]
        prompt = (ROOT / "tasks/prompts" / f"{iid}.md").read_text().strip()
        sources = {"pr_url": f"https://github.com/tobymao/sqlglot/pull/{pr}",
                   "issue_url": f"https://github.com/tobymao/sqlglot/issues/{q['linked_issue']}" if q["linked_issue"] else None}
        task.update(problem_statement=prompt, prompt_status="ai_drafted_from_issue_and_pr", prompt_version=2, task_version=1,
                    tier=q["size"], batch="clean50_a", category=q["category"], sources=sources)
        (ROOT / "tasks/instances" / f"{iid}.json").write_text(json.dumps(task, indent=1))
        entry = {"instance_id": iid, "pr": pr, "category": q["category"], "size_label": q["size"], "month": q["month"],
                 "area": q["area"], "subject": q["subject"], "sources": sources,
                 "base_commit": task["base_commit"], "fix_commit": task["fix_commit"],
                 "src_files": len(task["strata"]["src_files"]), "src_lines_changed": task["strata"]["src_lines_changed"],
                 "base_image": task["base_image"], "image_name": spec["image_name"], "image_id": spec["image_id"],
                 "grader_version": v["eval_version"], "task_version": 1, "prompt_version": 2,
                 "n_fail_to_pass": len(spec["FAIL_TO_PASS"]), "n_pass_to_pass": len(spec["PASS_TO_PASS"]),
                 "hidden_test_files": spec["hidden_test_files"],
                 "validation": {"base_runs": 2, "reference_runs": 2, "valid": True, "reference_clean": True, "unstable_tests": 0,
                                "collection_errors": 0, "seconds": [r["duration_s"] for r in runs]},
                 "prompt_examples": {"total": len(checks), "bug_examples": sum(1 for c in checks if c["base"] != c["expected"]),
                                     "holds_on_base": sum(1 for c in checks if c["base"] == c["expected"]), "all_ok": True},
                 "empty_patch": empty["category"], "status": "validated"}
        man["tasks"] = [t for t in man["tasks"] if t["instance_id"] != iid] + [entry]
        print(f"added {iid}: {q['category']}/{q['size']} f2p={entry['n_fail_to_pass']} examples={len(checks)}")
    man["tasks"].sort(key=lambda t: (t["category"], t["size_label"], t["pr"]))
    man["counts"] = {"total": len(man["tasks"]),
                     **{f"{c}/{s}": sum(1 for t in man["tasks"] if t["category"] == c and t["size_label"] == s) for c in ("A1", "A2") for s in ("easy", "mid")}}
    MANIFEST.write_text(json.dumps(man, indent=1))
    (ROOT / "tasks/rounds/clean50_a.txt").write_text("".join(t["instance_id"] + "\n" for t in man["tasks"]))
    print("manifest:", man["counts"])


if __name__ == "__main__":
    main()
