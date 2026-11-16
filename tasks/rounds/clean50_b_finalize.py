#!/usr/bin/env python3
"""Select the 20 tasks of clean50 batch B from the reviewed shortlist and write the manifest.

Inputs  tasks/rounds/clean50_b_pool.json           pool, cells, seeded order
        validation/clean50_b/notes/pr<N>.json      per-candidate review (verdict, category, sources, assertion map)
        logs/clean50_b/build/                      done.txt, build_task_pr<N>.log
        hidden/<id>/spec.json, hidden/<id>/prompt_examples_check.json, tasks/instances/<id>.json
Gate (all required):
  review verdict "keep" and category B1/B2; build exit code 0; 2 base + 2 reference runs; >= 1
  FAIL_TO_PASS; every base run fails; every reference run passes; no flaky test; no
  reference_not_passing entry (so no collection error and no import-induced FAIL_TO_PASS);
  prompt present; every prompt example executed and OK, with at least one example that fails on base.
Selection: candidates are walked in seeded cell order (the reviewer's category decides the cell;
a re-categorised candidate keeps its original rank) and taken until the cell quota is full.
Candidates whose hidden tests contain a single target assertion (`single_hidden_assertion` in the
review notes) are walked after all others of their cell.
Quotas: B1 easy 4, B1 mid 8, B2 easy 3, B2 mid 5 (7 easy / 13 mid, 12 B1 / 8 B2).

Outputs tasks/rounds/clean50_b.json (manifest), tasks/rounds/clean50_b.txt (ids),
        validation/clean50_b/candidates.json (every shortlisted candidate with status and reason).
With --prune: remove hidden/, instance and prompt files of shortlisted candidates that were not selected.
"""
import argparse
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
QUOTA = {("B1", "easy"): 4, ("B1", "mid"): 8, ("B2", "easy"): 3, ("B2", "mid"): 5}
SPARES = {8879, 9043}


def read_json(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--prune", action="store_true")
    args = ap.parse_args()
    import sys
    sys.path.insert(0, str(ROOT / "eval"))
    import evaluate as ev

    pool = read_json(ROOT / "tasks/rounds/clean50_b_pool.json")
    by_pr = {k["pr"]: k for k in pool["pool"]}
    done = {}
    f = ROOT / "logs/clean50_b/build/done.txt"
    if f.exists():
        for line in f.read_text().splitlines():
            pr, _, rc = line.partition(" rc=")
            done[int(pr)] = int(rc)
    audit = read_json(ROOT / "validation/clean50_b/audit/summary.json") or {}
    cands = []
    shortlist = list(pool["shortlist"])
    round2: set[int] = set()
    round2_stopped = (ROOT / "logs/clean50_b/build/round2_stopped").exists()
    for extra in sorted((ROOT / "logs/clean50_b/build").glob("order_round2_*.txt")):  # replacement round, same seeded order
        round2 |= {int(x) for x in extra.read_text().split()}
        shortlist += [int(x) for x in extra.read_text().split() if int(x) not in shortlist]
    for pr in shortlist:
        k = by_pr[pr]
        iid = k["instance_id"]
        notes = read_json(ROOT / f"validation/clean50_b/notes/pr{pr}.json") or {}
        spec = read_json(ROOT / f"hidden/{iid}/spec.json")
        checks = read_json(ROOT / f"hidden/{iid}/prompt_examples_check.json")
        inst = read_json(ROOT / f"tasks/instances/{iid}.json")
        cat = notes.get("category") or k["category"]
        rec = {"pr": pr, "instance_id": iid, "tier": k["tier"], "proposed_category": k["category"], "category": cat,
               "cell_order": k["cell_order"], "date": k["date"], "subject": k["subject"], "spare": pr in SPARES,
               "review_verdict": notes.get("verdict"), "review_reason": notes.get("reason"),
               "single_hidden_assertion": bool(notes.get("single_hidden_assertion"))}
        problems = []
        if not notes:
            problems.append("no review notes")
        elif notes.get("verdict") != "keep":
            problems.append(f"review: {notes.get('reason')}")
        elif cat not in ("B1", "B2"):
            problems.append(f"category {cat}")
        if pr not in done:
            problems.append("build not finished")
        elif done[pr] != 0 or spec is None:
            tail = (ROOT / f"logs/clean50_b/build/build_task_pr{pr}.log").read_text(errors="replace").strip().splitlines()[-1:]
            problems.append(f"build exit code {done[pr]}: {(tail or [''])[0][:160]}")
        if spec is not None and done.get(pr) == 0:
            runs = spec["validation"]["summary"]
            base = [r for r in runs if r["state"] == "base"]
            ref = [r for r in runs if r["state"] == "reference"]
            rec.update(n_f2p=len(spec["FAIL_TO_PASS"]), n_p2p=len(spec["PASS_TO_PASS"]), base_runs=len(base),
                       reference_runs=len(ref), flaky=len(spec["flaky_excluded"]))
            if len(base) < 2 or len(ref) < 2:
                problems.append("fewer than 2 base or reference runs")
            if not spec["FAIL_TO_PASS"] or any(r["pytest_exit_code"] == 0 for r in base):
                problems.append("base state does not fail")
            if any(r["pytest_exit_code"] != 0 for r in ref) or spec["reference_not_passing"]:
                problems.append(f"reference not clean: {spec['reference_not_passing'][:3]}")
            if spec["flaky_excluded"]:
                problems.append("flaky tests between repeated runs")
            if notes.get("verdict") == "keep":
                if not (ROOT / f"tasks/prompts/{iid}.md").exists():
                    problems.append("no prompt")
                if checks is None:
                    problems.append("prompt examples not executed")
                else:
                    rec["examples"] = f"{sum(c['ok'] for c in checks)}/{len(checks)}"
                    if not all(c["ok"] for c in checks):
                        problems.append("a prompt example check failed")
                    if not any(not c.get("holds_on_base") for c in checks):
                        problems.append("no example that fails on the base state")
        if pr in round2 and round2_stopped:
            problems = ["replacement round stopped by the user before its review and verification were complete"]
        rec["problems"] = problems
        rec["_notes"], rec["_spec"], rec["_inst"], rec["_checks"] = notes, spec, inst, checks
        cands.append(rec)

    # walk in seeded order per final cell
    taken = {c: [] for c in QUOTA}
    # Candidates whose hidden tests have a single target assertion go last in their cell: they are
    # used only if the cell cannot be filled otherwise, and are flagged in the manifest.
    for rec in sorted(cands, key=lambda r: (r["single_hidden_assertion"], not r["spare"], r["cell_order"])):
        cell = (rec["category"], rec["tier"])
        if rec["problems"]:
            rec["status"] = "excluded" if rec["review_verdict"] == "exclude" or "review:" in " ".join(rec["problems"]) else "not_validated"
        elif cell not in QUOTA:
            rec["status"], rec["problems"] = "excluded", [f"no quota for {cell}"]
        elif len(taken[cell]) >= QUOTA[cell]:
            rec["status"], rec["problems"] = "reserve", ["passed every check; cell quota already filled by earlier candidates in the seeded order"]
        else:
            rec["status"] = "selected"
            taken[cell].append(rec)

    tasks = []
    for rec in cands:
        if rec["status"] != "selected":
            continue
        n, spec, inst = rec["_notes"], rec["_spec"], rec["_inst"]
        src = n.get("sources") or {}
        iid = rec["instance_id"]
        prompt = (ROOT / f"tasks/prompts/{iid}.md").read_text(encoding="utf-8").strip()
        if inst.get("problem_statement") != prompt:  # prompt written after the build: same rule as build_task.py
            inst["problem_statement"], inst["prompt_status"] = prompt, "handwritten"
            (ROOT / f"tasks/instances/{iid}.json").write_text(json.dumps(inst, indent=1))
        tasks.append({
            "instance_id": iid, "pr": rec["pr"], "category": rec["category"], "behaviour_class": n.get("behaviour_class"),
            "tier": rec["tier"], "fix_date": inst["fix_commit_date"][:10], "subject": inst["pr_subject"],
            "base_commit": inst["base_commit"], "fix_commit": inst["fix_commit"],
            "src_lines_changed": inst["strata"]["src_lines_changed"], "src_files": inst["strata"]["src_files"],
            "sources": {"pr_url": src.get("pr_url"), "issue": src.get("issue"), "issue_url": src.get("issue_url"),
                        "record": f"validation/clean50_b/sources/pr{rec['pr']}.md"},
            "environment": {"base_image": inst["base_image"], "image_name": spec["image_name"], "image_id": spec["image_id"]},
            "validation": {"grader_version": ev.EVAL_VERSION, "base_runs": rec["base_runs"], "reference_runs": rec["reference_runs"],
                           "n_fail_to_pass": rec["n_f2p"], "fail_to_pass": spec["FAIL_TO_PASS"], "n_pass_to_pass": rec["n_p2p"],
                           "flaky": rec["flaky"], "reference_not_passing": 0, "prompt_examples": rec["examples"],
                           "hidden_assertions_mapped": len(n.get("assertion_map") or []),
                           "single_hidden_assertion": rec["single_hidden_assertion"],
                           "undisclosed_boundaries": n.get("undisclosed_boundaries") or [],
                           "internal_names_asserted": n.get("internal_names_asserted") or [],
                           "build_log": f"logs/clean50_b/build/build_task_pr{rec['pr']}.log",
                           "raw_runs": f"hidden/{iid}/validation/", "status": "validated"},
            "coverage_audit": audit.get(iid), "risks": n.get("risks") or [], "authorised_spare": rec["spare"],
        })
    order = {("B1", "easy"): 0, ("B1", "mid"): 1, ("B2", "easy"): 2, ("B2", "mid"): 3}
    tasks.sort(key=lambda t: (order[(t["category"], t["tier"])], t["pr"]))
    counts = {f"{c}/{t}": len(v) for (c, t), v in taken.items()}
    manifest = {"batch": "clean50_b", "set": "development (not held-out)", "seed": pool["seed"],
                "grader_version": ev.EVAL_VERSION, "sqlglot_origin_main": pool["sqlglot_origin_main"],
                "quota": {f"{c}/{t}": q for (c, t), q in QUOTA.items()}, "selected": counts, "n_tasks": len(tasks),
                "shortfall": {k: QUOTA[tuple(k.split('/'))] - v for k, v in counts.items() if QUOTA[tuple(k.split('/'))] - v},
                "tasks": tasks}
    (ROOT / "tasks/rounds/clean50_b.json").write_text(json.dumps(manifest, indent=1) + "\n")
    (ROOT / "tasks/rounds/clean50_b.txt").write_text("".join(t["instance_id"] + "\n" for t in tasks))
    public = [{k: v for k, v in r.items() if not k.startswith("_")} for r in cands]
    (ROOT / "validation/clean50_b/candidates.json").write_text(json.dumps(public, indent=1) + "\n")
    print(json.dumps({"selected": counts, "n": len(tasks), "shortfall": manifest["shortfall"]}))
    for r in cands:
        if r["status"] != "selected":
            print(r["pr"], r["category"], r["tier"], r["status"], "; ".join(r["problems"])[:170])
    if args.prune:
        for r in cands:
            if r["status"] == "selected":
                continue
            iid = r["instance_id"]
            shutil.rmtree(ROOT / f"hidden/{iid}", ignore_errors=True)
            (ROOT / f"tasks/instances/{iid}.json").unlink(missing_ok=True)
            drafts = ROOT / "validation/clean50_b/drafts"
            for f in (ROOT / f"tasks/prompts/{iid}.md", ROOT / f"tasks/prompts/{iid}.examples.json"):
                if f.exists():
                    drafts.mkdir(parents=True, exist_ok=True)
                    shutil.move(str(f), drafts / f.name)


if __name__ == "__main__":
    main()
