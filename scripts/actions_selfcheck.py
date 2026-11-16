#!/usr/bin/env python3
"""No-API check of the grader on a fresh machine, compared with the task's recorded validation.

Three graded runs of one task, each in a fresh container:
  base       hidden tests on the unmodified base commit -> must NOT be resolved, every FAIL_TO_PASS not passing
  reference  the reference patch                         -> must be resolved
  empty      an empty submission                         -> must be category empty_patch
The per-test results of `base` and `reference` are then compared with the results recorded when the
task was built (hidden/<id>/validation/{base,reference}_run1/test_results.json).

Exit code 0 only if all three outcomes are as expected and no test status differs.

Usage: python scripts/actions_selfcheck.py --instance-id sqlglot__pr9088 --out-dir logs/actions/<run>/selfcheck \
           --workers 2 --cpus 2 --memory 4g
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "eval"))
import evaluate as ev  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--instance-id", required=True)
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--cpus")
    ap.add_argument("--memory")
    args = ap.parse_args()
    iid, hidden = args.instance_id, ROOT / "hidden" / args.instance_id
    spec = json.loads((hidden / "spec.json").read_text())
    reference = (hidden / "reference.patch").read_text()
    info = {"instance_id": iid, "patch_files_kept": [], "patch_files_dropped": [], "patch_bytes": 0}
    cases, problems = {}, []

    # base: an empty patch is normally not run at all, so call the container step directly.
    out = args.out_dir / iid / "base"
    rec = ev.run_tests_in_container(spec["image_name"], "", hidden, out, args.workers,
                                    cpus=args.cpus, memory=args.memory)
    (out / "test_results.json").write_text(json.dumps(rec["tests"], indent=0, sort_keys=True))
    known = list(spec.get("known_failures") or (spec.get("reference_not_passing", []) + spec.get("flaky_excluded", [])))
    res = ev.grade(rec, spec["FAIL_TO_PASS"], spec["PASS_TO_PASS"], info, known)
    (out / "score.json").write_text(json.dumps(res, indent=2))
    cases["base"] = (res, rec["tests"])
    if res["category"] != ev.FUNCTIONAL_FAIL or res["f2p_passed"] != 0:
        problems.append(f"base: expected functional_fail with 0 FAIL_TO_PASS passing, got {res['category']} "
                        f"f2p={res['f2p_passed']}/{res['f2p_total']} infra={res.get('infra_error')}")

    res = ev.evaluate(iid, reference, args.out_dir / iid / "reference", ROOT / "hidden", workers=args.workers,
                      cpus=args.cpus, memory=args.memory)
    tests = json.loads((args.out_dir / iid / "reference" / "test_results.json").read_text())
    cases["reference"] = (res, tests)
    if res["category"] != ev.RESOLVED:
        problems.append(f"reference: expected resolved, got {res['category']} infra={res.get('infra_error')}")
    for f in ("submitted.patch", "applied.patch"):  # do not ship the reference patch with the evidence
        (args.out_dir / iid / "reference" / f).unlink(missing_ok=True)

    res = ev.evaluate(iid, "", args.out_dir / iid / "empty", ROOT / "hidden", workers=args.workers)
    cases["empty"] = (res, {})
    if res["category"] != ev.EMPTY_PATCH:
        problems.append(f"empty: expected empty_patch, got {res['category']}")

    summary = {"instance_id": iid, "eval_version": ev.EVAL_VERSION, "cases": {}, "comparison": {}}
    for name, (res, _) in cases.items():
        summary["cases"][name] = {k: res.get(k) for k in ("category", "resolved", "score", "f2p_passed", "f2p_total",
                                                          "p2p_not_passed", "p2p_total", "duration_s", "resources")}
    for name in ("base", "reference"):
        recorded_path = hidden / "validation" / f"{name}_run1" / "test_results.json"
        if not recorded_path.exists():
            problems.append(f"{name}: no recorded validation results to compare with")
            continue
        recorded = {k: v for k, v in json.loads(recorded_path.read_text()).items() if k not in ev.EXCLUDED_TESTS}
        here = cases[name][1]
        diff = {t: [recorded.get(t, "missing"), here.get(t, "missing")]
                for t in sorted(set(recorded) | set(here)) if recorded.get(t) != here.get(t)}
        summary["comparison"][name] = {"tests_recorded": len(recorded), "tests_here": len(here),
                                       "status_differences": len(diff), "sample": dict(list(diff.items())[:20])}
        if diff:
            problems.append(f"{name}: {len(diff)} test statuses differ from the recorded validation")
    summary["problems"] = problems
    summary["ok"] = not problems
    (args.out_dir / iid / "actions_selfcheck.json").write_text(json.dumps(summary, indent=1))
    print(json.dumps(summary, indent=1))
    sys.exit(0 if summary["ok"] else 1)


if __name__ == "__main__":
    main()
