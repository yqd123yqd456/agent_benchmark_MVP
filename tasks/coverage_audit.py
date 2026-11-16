#!/usr/bin/env python3
"""Sub-requirement coverage audit for composite tasks (no model, no API).

For every member PR of a composite task a "leave-one-out" variant is built: the reference state
with that PR reverted (three-way `git revert` in a scratch clone), expressed as a patch on the
task's start state. The variant is run against the
test files that contain the task's FAIL_TO_PASS tests. A requirement counts as covered only if
  * the variant could be built (the PR's change reverse-applies cleanly on the reference state),
  * the variant is not simply broken (import errors / mass failures are not evidence), and
  * at least one FAIL_TO_PASS test fails, so the grader would not return `resolved`.
Everything else is recorded as what it is: `not_covered` (the variant passes every target test),
`not_separable`, `variant_broken`, or `unverified`.

Usage: python tasks/coverage_audit.py --out tasks/rounds/r4_composite_coverage.json [--ids ...]
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "eval"))
import evaluate as ev  # noqa: E402


def git(repo, *args) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, check=True).stdout


def build_variant(repo: Path, scratch: Path, base: str, fix: str, member_sha: str) -> tuple[str | None, str]:
    """Reference state minus one member PR, as a patch relative to the task's start state.

    Done with `git revert --no-commit` (a three-way merge) in a scratch clone of upstream, so a
    member is only reported as not separable when its change really conflicts with later members.
    """
    if not (scratch / ".git").exists():
        scratch.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "clone", "-q", "--shared", "--no-checkout", str(repo), str(scratch)], check=True)
        subprocess.run(["git", "-C", str(scratch), "config", "user.email", "audit@example.invalid"], check=True)
        subprocess.run(["git", "-C", str(scratch), "config", "user.name", "audit"], check=True)
    run = lambda *a: subprocess.run(["git", "-C", str(scratch), *a], capture_output=True, text=True)  # noqa: E731
    run("reset", "-q", "--hard")
    run("checkout", "-q", "-f", "--detach", fix)
    r = run("revert", "--no-commit", member_sha)
    if r.returncode != 0:
        conflicts = run("diff", "--name-only", "--diff-filter=U").stdout.split()
        run("revert", "--abort")
        run("reset", "-q", "--hard")
        return None, "not_separable: reverting this PR on the reference state conflicts in " + ", ".join(conflicts)[:200]
    patch = run("diff", "--binary", "--no-renames", base, "--", "sqlglot/").stdout
    run("reset", "-q", "--hard")
    return patch, "ok"


def build_variant_by_line_removal(repo: Path, scratch: Path, base: str, fix: str, member_parent: str, member_sha: str):
    """Fallback for members whose revert conflicts: if the member only ADDS source lines, delete
    exactly those lines from the reference state. Returns (patch | None, note)."""
    run = lambda *a: subprocess.run(["git", "-C", str(scratch), *a], capture_output=True, text=True)  # noqa: E731
    diff = git(repo, "diff", "-U0", "--no-renames", member_parent, member_sha, "--", "sqlglot/")
    per_file: dict[str, list[str]] = {}
    current = None
    for line in diff.splitlines():
        if line.startswith("+++ b/"):
            current = line[6:]
        elif line.startswith("--- ") or line.startswith("diff ") or line.startswith("index ") or line.startswith("@@"):
            continue
        elif line.startswith("-"):
            return None, "not_separable: revert conflicts and the PR also removes/changes source lines"
        elif line.startswith("+") and current:
            per_file.setdefault(current, []).append(line[1:])
    run("reset", "-q", "--hard")
    run("checkout", "-q", "-f", "--detach", fix)
    for rel, added in per_file.items():
        path = scratch / rel
        lines = path.read_text().split("\n")
        pos = 0
        for a in added:
            try:
                i = lines.index(a, pos)
            except ValueError:
                try:
                    i = lines.index(a)
                except ValueError:
                    run("reset", "-q", "--hard")
                    return None, f"not_separable: an added line of this PR is no longer present verbatim in {rel}"
            del lines[i]
            pos = i
        path.write_text("\n".join(lines))
    patch = run("diff", "--binary", "--no-renames", base, "--", "sqlglot/").stdout
    run("reset", "-q", "--hard")
    return patch, "ok (exactly the source lines added by this PR were deleted from the reference state)"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ids", nargs="*")
    ap.add_argument("--list", type=Path, default=ROOT / "tasks/rounds/r4_composite.txt")
    ap.add_argument("--repo-dir", type=Path, default=ROOT / ".cache/sqlglot")
    ap.add_argument("--work-dir", type=Path, default=ROOT / ".build/coverage")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--retry-status", nargs="*", default=[],
                    help="only re-check requirements whose recorded omission_check is one of these")
    args = ap.parse_args()
    ids = args.ids or [l.strip() for l in args.list.read_text().splitlines() if l.strip()]
    result = json.loads(args.out.read_text()) if args.out.exists() else {}
    for iid in ids:
        hidden = ROOT / "hidden" / iid
        spec = json.loads((hidden / "spec.json").read_text())
        task = json.loads((ROOT / "tasks/instances" / f"{iid}.json").read_text())
        reference = (hidden / "reference.patch").read_text()
        f2p = spec["FAIL_TO_PASS"]
        test_paths = sorted({t.split("::")[0].rsplit(".", 1)[0].replace(".", "/") + ".py" for t in f2p})
        checks_path = hidden / "prompt_examples_check.json"
        examples = json.loads(checks_path.read_text()) if checks_path.exists() else []
        ex_parts = json.loads((ROOT / "tasks/prompts" / f"{iid}.examples.json").read_text()) if (ROOT / "tasks/prompts" / f"{iid}.examples.json").exists() else []
        reqs = []
        previous = {r["part"]: r for r in result.get(iid, {}).get("requirements", [])}
        for k, pr in enumerate(task["member_prs"], 1):
            if args.retry_status and k in previous and previous[k]["omission_check"] not in args.retry_status:
                reqs.append(previous[k])
                continue
            line = git(args.repo_dir, "log", "--first-parent", "--format=%H\t%P\t%s", "-F", f"--grep=(#{pr})", "origin/main")
            sha, parent, subject = next(l.split("\t", 2) for l in line.splitlines() if l.rstrip().endswith(f"(#{pr})"))
            member_patch = git(args.repo_dir, "diff", "--binary", "--no-renames", parent, sha, "--", "sqlglot/")
            own_tests = [f for f in git(args.repo_dir, "diff", "--name-only", parent, sha, "--", "tests").split("\n") if f]
            part_examples = [dict(c, **{"part": e.get("part")}) for c, e in zip(examples, ex_parts) if e.get("part") == k]
            req = {"requirement_id": f"{iid}/part{k}", "part": k, "source_pr": pr, "source_subject": subject,
                   "prompt_section": f"## Part {k}", "pr_test_files": own_tests,
                   "prompt_examples": len(part_examples),
                   "prompt_examples_discriminative": sum(1 for e in part_examples if e.get("ok") and e.get("base") != e.get("expected")),
                   # base already satisfies the requirement as far as the checked prompt examples can tell
                   "satisfied_on_base_per_examples": (all(e.get("base") == e.get("expected") for e in part_examples) if part_examples else None),
                   "reference_satisfies_per_examples": (all(e.get("reference") == e.get("expected") for e in part_examples) if part_examples else None)}
            variant, note = build_variant(args.repo_dir.resolve(), args.work_dir / "_scratch_repo", task["base_commit"],
                                          task["fix_commit"], sha)
            method = "git revert of the member PR on the reference state"
            if variant is None and note.startswith("not_separable"):
                variant, note2 = build_variant_by_line_removal(args.repo_dir.resolve(), args.work_dir / "_scratch_repo",
                                                               task["base_commit"], task["fix_commit"], parent, sha)
                note = note2 if variant is not None else note + " | " + note2
                method = "deletion of the source lines this PR added"
            req["variant_method"] = method if variant is not None else None
            if variant is None:
                req.update(omission_check="not_separable" if note.startswith("not_separable") else "unverified", note=note,
                           detecting_tests=[], covered=None)
            elif not variant.strip():
                req.update(omission_check="unverified", note="variant equals the start state", detecting_tests=[], covered=None)
            else:
                out = args.work_dir / iid / f"without_pr{pr}"
                res = ev.evaluate(iid, variant, out, ROOT / "hidden", workers=args.workers, test_paths=test_paths)
                tests = json.loads((out / "test_results.json").read_text()) if (out / "test_results.json").exists() else {}
                p2p_in_run = [t for t in spec["PASS_TO_PASS"] if t in tests]
                p2p_bad = [t for t in p2p_in_run if tests[t] != "passed"]
                failing = sorted(t for t, st in res.get("f2p_status", {}).items() if st != "passed")
                collection = sorted(t for t, st in tests.items() if st == "error" and t.startswith("::"))
                broken = bool(collection) or not tests or (len(p2p_bad) > max(5, 0.2 * max(1, len(p2p_in_run))))
                if broken:
                    status = "variant_broken"
                elif failing:
                    status = "covered"
                else:
                    status = "not_covered"
                req.update(omission_check=status, covered=(status == "covered") if status in ("covered", "not_covered") else None,
                           detecting_tests={t: res["f2p_status"][t] for t in failing},
                           variant={"f2p_failing": len(failing), "f2p_total": len(f2p), "p2p_checked": len(p2p_in_run),
                                    "p2p_not_passed": len(p2p_bad), "collection_errors": collection,
                                    "tests_in_run": len(tests), "scope": "test files that contain FAIL_TO_PASS tests"},
                           note="reference minus this PR's source change; " + note)
            reqs.append(req)
            print(f"{req['requirement_id']:32} PR#{pr:<5} {req['omission_check']:15} detecting={len(req['detecting_tests'])} "
                  f"base_ok_per_examples={req['satisfied_on_base_per_examples']} | {subject[:60]}", flush=True)
        result[iid] = {"task_version": spec.get("task_version", 1), "eval_version": ev.EVAL_VERSION, "n_f2p": len(f2p),
                       "requirements": reqs,
                       "summary": {s: sum(r["omission_check"] == s for r in reqs)
                                   for s in ("covered", "not_covered", "not_separable", "variant_broken", "unverified")}}
        args.out.write_text(json.dumps(result, indent=1))


if __name__ == "__main__":
    main()
