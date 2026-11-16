#!/usr/bin/env python3
"""Round-5 ledger: status of every pool candidate, admission gate, validated id list.

Reads   tasks/rounds/r5_hardpool.json            fixed pool and order
        logs/cloud/r5_hardsingle_build/           started.txt, done.txt, build_task_pr<N>.log
        hidden/<id>/spec.json, hidden/<id>/prompt_examples_check.json
        tasks/prompts/<id>.md, tasks/rounds/r5_notes/pr<N>.json
Writes  tasks/rounds/r5_hardsingle_ledger.json   one record per candidate
        tasks/rounds/r5_hardsingle.txt           validated ids, pool order
        (with --sync-instances) problem_statement/prompt_status of validated instance files

Status values: queued, building, validated, pending_verification, excluded, blocked.
Admission gate (all must hold for "validated"):
  build finished with exit code 0; 2 base and 2 reference runs; spec valid (>= 1 FAIL_TO_PASS);
  no flaky test; both reference runs exit 0; any `reference_not_passing` entry is only a
  collection-error record of the base run (id starts with "::"); a prompt and notes exist; every
  prompt example was executed and is OK; the notes say an added test checks the new behaviour and
  do not recommend exclusion.
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOG = ROOT / "logs/cloud/r5_hardsingle_build"


def read_json(p: Path):
    try:
        return json.loads(p.read_text())
    except (OSError, ValueError):
        return None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sync-instances", action="store_true")
    ap.add_argument("--stopped", action="store_true", help="the build queue was stopped: queued/building -> not_attempted")
    args = ap.parse_args()
    pool = json.loads((ROOT / "tasks/rounds/r5_hardpool.json").read_text())
    started = set((LOG / "started.txt").read_text().split()) if (LOG / "started.txt").exists() else set()
    done = {}
    if (LOG / "done.txt").exists():
        for line in (LOG / "done.txt").read_text().splitlines():
            pr, _, rc = line.partition(" rc=")
            done[pr] = int(rc)
    records, validated = [], []
    # Entries frozen when the round was stopped (their task files no longer exist); see the file's note.
    snapshot = (read_json(ROOT / "tasks/rounds/r5_stop_snapshot.json") or {}).get("records", {}) if args.stopped else {}
    for c in pool["pool"]:
        pr, iid = str(c["pr"]), c["instance_id"]
        rec = {k: c[k] for k in ("order", "pr", "instance_id", "date", "subject", "src_lines_changed",
                                 "composite_overlap", "tests_reference_internals", "ai_tagged_upstream")}
        rec["n_src_files"] = len(c["src_files"])
        reasons: list[str] = []
        notes = read_json(ROOT / f"tasks/rounds/r5_notes/pr{pr}.json") or {}
        spec = read_json(ROOT / f"hidden/{iid}/spec.json")
        checks = read_json(ROOT / f"hidden/{iid}/prompt_examples_check.json")
        prompt = ROOT / f"tasks/prompts/{iid}.md"
        rec.update(prompt_written=prompt.exists(), notes_recommend=notes.get("recommend"),
                   notes_reason=notes.get("reason"), prompt_source=notes.get("prompt_source"),
                   interface_contract_items=notes.get("interface_contract_items"),
                   reference_detail_assertions=notes.get("reference_detail_assertions"),
                   risks=notes.get("risks"), related=notes.get("related") or notes.get("dependency"))
        if pr in snapshot and spec is None:
            status, reasons = snapshot[pr]["status"], list(snapshot[pr]["reasons"])
        elif pr not in started:
            status = "not_attempted" if args.stopped else "queued"
            if args.stopped:
                reasons.append("round stopped by the user before this candidate was built")
        elif pr not in done:
            status = "not_attempted" if args.stopped else "building"
            if args.stopped:
                reasons.append("build interrupted when the round was stopped; partial output removed")
        elif spec is None or (done[pr] != 0 and not spec.get("validation", {}).get("summary")):
            status = "blocked"
            tail = (LOG / f"build_task_pr{pr}.log").read_text(errors="replace").strip().splitlines()[-1:]
            reasons.append(f"build exit code {done[pr]}" + (" (timeout 1500 s)" if done[pr] == 124 else "")
                           + (f": {tail[0][:200]}" if tail else ""))
        else:
            v = spec["validation"]
            runs = v["summary"]
            base = [r for r in runs if r["state"] == "base"]
            ref = [r for r in runs if r["state"] == "reference"]
            real_ref_fail = [t for t in spec["reference_not_passing"] if not t.startswith("::")]
            n_added_tests = None
            rec.update(n_f2p=len(spec["FAIL_TO_PASS"]), n_p2p=len(spec["PASS_TO_PASS"]),
                       flaky=len(spec["flaky_excluded"]), base_runs=len(base), reference_runs=len(ref),
                       reference_not_passing=spec["reference_not_passing"],
                       collection_induced_f2p=bool(notes.get("collection_induced_f2p"))
                       or any(t.startswith("::") for t in spec["reference_not_passing"]),
                       examples=None if checks is None else f"{sum(c_['ok'] for c_ in checks)}/{len(checks)}")
            rec["partial_score_reliable"] = not rec["collection_induced_f2p"]
            hard_fail = []
            if not spec["FAIL_TO_PASS"]:
                hard_fail.append("no FAIL_TO_PASS test (base does not fail)")
            if any(r["pytest_exit_code"] != 0 for r in ref) or real_ref_fail:
                hard_fail.append(f"reference state does not pass: {real_ref_fail[:3]}")
            if spec["flaky_excluded"]:
                hard_fail.append(f"{len(spec['flaky_excluded'])} flaky test(s) between repeated runs")
            if notes.get("recommend") == "exclude":
                hard_fail.append(f"prompt author: {notes.get('reason')}")
            if notes and notes.get("behaviour_tests_present") is False:
                hard_fail.append("no added test checks the new behaviour")
            pending = []
            if len(base) < 2 or len(ref) < 2:
                pending.append("fewer than 2 base or reference runs")
            if not prompt.exists():
                pending.append("no prompt")
            if not notes:
                pending.append("no notes")
            if checks is None:
                pending.append("examples not executed")
            elif not all(c_["ok"] for c_ in checks):
                pending.append("an example check failed")
            if hard_fail:
                status, reasons = "excluded", hard_fail
            elif pending:
                status, reasons = "pending_verification", pending
            else:
                status = "validated"
                validated.append(iid)
                if notes.get("recommend") == "review":
                    reasons.append(f"flagged for human review: {notes.get('reason')}")
                if args.sync_instances:
                    inst_p = ROOT / f"tasks/instances/{iid}.json"
                    inst = json.loads(inst_p.read_text())
                    text = prompt.read_text(encoding="utf-8").strip()
                    if inst.get("problem_statement") != text:
                        inst["problem_statement"], inst["prompt_status"] = text, "handwritten"
                        inst_p.write_text(json.dumps(inst, indent=1))
        rec["status"], rec["reasons"] = status, reasons
        records.append(rec)
    counts: dict[str, int] = {}
    for r in records:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    out = {"pool_file": "tasks/rounds/r5_hardpool.json", "stages": pool["stages"], "counts": counts, "records": records}
    (ROOT / "tasks/rounds/r5_hardsingle_ledger.json").write_text(json.dumps(out, indent=1) + "\n")
    (ROOT / "tasks/rounds/r5_hardsingle.txt").write_text("".join(i + "\n" for i in validated))
    print(json.dumps(counts))
    for r in records:
        if r["status"] not in ("queued", "validated", "not_attempted"):
            print(r["pr"], r["status"], "; ".join(r["reasons"])[:220])


if __name__ == "__main__":
    main()
