#!/usr/bin/env python3
"""Build and validate one task from a merged sqlglot PR.

Steps
  1. Resolve the PR's squash commit (fix) and its parent (base) in a local clone.
  2. Export the base snapshot and build the task image (no upstream git history inside).
  3. Store hidden material OUTSIDE the image: post-fix test files and the reference patch.
  4. Validate through the real grader, each run in a fresh container:
       base + hidden tests      -> some tests must fail
       reference + hidden tests -> those tests must pass
     FAIL_TO_PASS = not passing in every base run and passing in every reference run.
     PASS_TO_PASS = passing in every run of both. Tests with inconsistent status are dropped.

Usage:
  python tasks/build_task.py --repo-dir .cache/sqlglot --pr 9088
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "eval"))
import evaluate as ev  # noqa: E402

REPO_URL = "https://github.com/tobymao/sqlglot"
# duckdb 2.0.0 (2026-10-21) made two upstream tests fail on older sqlglot commits, so commits
# before that date are built on the legacy dependency set (see environment/requirements-legacy.txt).
LEGACY_CUTOFF = "2026-10-21"
BASE_IMAGES = {"current": "sqlglot-bench-base:py312", "legacy": "sqlglot-bench-base:py312-legacy"}


def git(repo: Path, *args: str, binary: bool = False):
    p = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, check=True)
    return p.stdout if binary else p.stdout.decode("utf-8", errors="replace")


def resolve_pr(repo: Path, pr: int, ref: str) -> tuple[str, str, str, str]:
    log = git(repo, "log", "--first-parent", "--format=%H\t%P\t%cI\t%s", "-F", f"--grep=(#{pr})", ref)
    hits = [l.split("\t", 3) for l in log.splitlines() if l.rstrip().endswith(f"(#{pr})")]
    if len(hits) != 1:
        raise SystemExit(f"expected exactly one first-parent commit for PR #{pr}, found {len(hits)}")
    sha, parents, date, subject = hits[0]
    if len(parents.split()) != 1:
        raise SystemExit(f"PR #{pr}: commit {sha} is not a single-parent (squash) commit")
    return sha, parents, date, subject


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo-dir", type=Path, required=True, help="local clone of tobymao/sqlglot (full history)")
    ap.add_argument("--pr", type=int, help="single-PR task")
    ap.add_argument("--window", type=int, nargs=2, metavar=("FIRST_PR", "LAST_PR"),
                    help="composite task: all consecutive first-parent commits from FIRST_PR to LAST_PR")
    ap.add_argument("--ref", default="origin/main")
    ap.add_argument("--base-image", default="auto", help="'auto' (by fix-commit date) or an image name")
    ap.add_argument("--tasks-dir", type=Path, default=ROOT / "tasks" / "instances")
    ap.add_argument("--hidden-root", type=Path, default=ROOT / "hidden")
    ap.add_argument("--prompts-dir", type=Path, default=ROOT / "tasks" / "prompts")
    ap.add_argument("--build-dir", type=Path, default=ROOT / ".build")
    ap.add_argument("--runs", type=int, default=2, help="validation repetitions of the reference state")
    ap.add_argument("--base-runs", type=int, help="validation repetitions of the base state (default: --runs)")
    ap.add_argument("--workers", type=int, default=ev.DEFAULT_WORKERS)
    ap.add_argument("--timeout", type=int, default=ev.DEFAULT_TIMEOUT)
    ap.add_argument("--task-version", type=int, default=1,
                    help="bump when the prompt, start state or hidden tests of a task change")
    ap.add_argument("--image-only", action="store_true",
                    help="only (re)build the task image and check that the committed hidden material matches; "
                         "do not re-validate or rewrite hidden/ and tasks/instances/")
    args = ap.parse_args()

    repo = args.repo_dir
    member_prs: list[int] = []
    if args.window:
        first, last = args.window
        _, base, _, _ = resolve_pr(repo, first, args.ref)
        fix, _, date, _ = resolve_pr(repo, last, args.ref)
        chain = git(repo, "log", "--first-parent", "--reverse", "--format=%s", f"{base}..{fix}").splitlines()
        for subj in chain:
            m = re.search(r"\(#(\d+)\)$", subj)
            if not m:
                raise SystemExit(f"window contains a commit without a PR number: {subj!r}")
            member_prs.append(int(m.group(1)))
        if member_prs[0] != first or member_prs[-1] != last:
            raise SystemExit(f"window {first}..{last} is not a first-parent range (got {member_prs})")
        subject = f"composite of {len(member_prs)} consecutive PRs: " + ", ".join(f"#{p}" for p in member_prs)
        iid = f"sqlglot__w{first}_{last}"
        image = f"sqlglot-bench:w{first}_{last}"
    elif args.pr:
        fix, base, date, subject = resolve_pr(repo, args.pr, args.ref)
        iid = f"sqlglot__pr{args.pr}"
        image = f"sqlglot-bench:pr{args.pr}"
    else:
        raise SystemExit("give --pr or --window")
    if args.base_image == "auto":
        args.base_image = BASE_IMAGES["legacy" if date[:10] < LEGACY_CUTOFF else "current"]
    timings: dict[str, float] = {}

    # --- classify changed files -------------------------------------------------------
    changes = [l.split("\t") for l in git(repo, "diff", "--name-status", "--no-renames", base, fix).splitlines()]
    src = [p for s, p in changes if p.startswith("sqlglot/")]
    test_changed = [p for s, p in changes if p.startswith("tests/") and s != "D"]
    test_deleted = [p for s, p in changes if p.startswith("tests/") and s == "D"]
    other = [p for s, p in changes if not p.startswith(("sqlglot/", "tests/"))]
    if not src or not (test_changed or test_deleted) or other:
        raise SystemExit(f"{iid} is not a src+tests-only change (src={src}, other={other})")

    # --- hidden material (never enters the image) -------------------------------------
    hidden = args.hidden_root / iid
    if not test_changed:
        raise SystemExit("PR only deletes tests; unsupported")
    tests_tar = git(repo, "archive", "--format=tar", fix, "--", *test_changed, binary=True)
    # Supplementary acceptance tests (tasks/acceptance/<id>/...): extra hidden test files for
    # requirements stated in the prompt that the upstream tests do not check. They never enter
    # the agent image. Their rationale is recorded in tasks/acceptance/<id>/README.md.
    acc_dir = ROOT / "tasks" / "acceptance" / iid
    supplementary = sorted(str(p.relative_to(acc_dir)) for p in acc_dir.rglob("*.py")) if acc_dir.is_dir() else []
    if supplementary:
        import io
        import tarfile
        buf = io.BytesIO()
        with tarfile.open(fileobj=io.BytesIO(tests_tar)) as src_tar, tarfile.open(fileobj=buf, mode="w") as out_tar:
            for member in src_tar.getmembers():
                out_tar.addfile(member, src_tar.extractfile(member) if member.isfile() else None)
            for rel in supplementary:
                data = (acc_dir / rel).read_bytes()
                info = tarfile.TarInfo(rel)
                info.size, info.mode = len(data), 0o644
                out_tar.addfile(info, io.BytesIO(data))
        tests_tar = buf.getvalue()
    deleted_txt = "".join(p + "\n" for p in test_deleted)
    reference = git(repo, "diff", "--binary", "--no-renames", base, fix, "--", "sqlglot/")
    if args.image_only:
        same = ((hidden / "tests.tar").read_bytes() == tests_tar
                and (hidden / "reference.patch").read_text(encoding="utf-8") == reference
                and (hidden / "deleted.txt").read_text() == deleted_txt)
        if not same:
            raise SystemExit(f"{iid}: committed hidden material differs from what this clone produces")
    else:
        hidden.mkdir(parents=True, exist_ok=True)
        (hidden / "tests.tar").write_bytes(tests_tar)
        (hidden / "deleted.txt").write_text(deleted_txt)
        (hidden / "reference.patch").write_text(reference, encoding="utf-8", newline="\n")

    # --- task image -------------------------------------------------------------------
    ctx = args.build_dir / iid
    if ctx.exists():
        shutil.rmtree(ctx)
    (ctx / "testbed").mkdir(parents=True)
    tar = subprocess.Popen(["git", "-C", str(repo), "archive", "--format=tar", base], stdout=subprocess.PIPE)
    subprocess.run(["tar", "-x", "-C", str(ctx / "testbed")], stdin=tar.stdout, check=True)
    if tar.wait() != 0:
        raise SystemExit("git archive failed")
    t0 = time.time()
    p = subprocess.run(["docker", "build", "-q", "--network", "none", "--build-arg", f"BASE_IMAGE={args.base_image}",
                        "-f", str(ROOT / "environment" / "Dockerfile.task"), "-t", image, str(ctx)],
                       capture_output=True, text=True)
    if p.returncode != 0:
        raise SystemExit(f"docker build failed:\n{p.stderr[-3000:]}")
    timings["image_build_s"] = round(time.time() - t0, 1)
    image_id = p.stdout.strip()
    shutil.rmtree(ctx)

    # --- leak checks on the image -----------------------------------------------------
    chk = subprocess.run(
        ["docker", "run", "--rm", "--network", "none", image, "bash", "-c",
         "cd /testbed && git rev-list --count HEAD && git status --porcelain | wc -l && "
         "python -c \"import sqlglot,sys; print(sqlglot.__file__)\" && "
         "(pip list 2>/dev/null | grep -ci '^sqlglot' || true)"],
        capture_output=True, text=True, check=True).stdout.split()
    leak = {"git_commits_in_image": int(chk[0]), "dirty_files": int(chk[1]),
            "sqlglot_imported_from": chk[2], "pip_sqlglot_packages": int(chk[3])}
    if leak != {"git_commits_in_image": 1, "dirty_files": 0,
                "sqlglot_imported_from": "/testbed/sqlglot/__init__.py", "pip_sqlglot_packages": 0}:
        raise SystemExit(f"image leak check failed: {leak}")

    if args.image_only:
        print(json.dumps({"instance_id": iid, "image": image, "image_id": image_id, "base_image": args.base_image,
                          "hidden_material_matches": True, "leak_check": leak}))
        return

    # --- validation through the grader ------------------------------------------------
    val_dir = hidden / "validation"
    if val_dir.exists():
        shutil.rmtree(val_dir)
    runs: dict[str, list[dict]] = {"base": [], "reference": []}
    summary = []
    for state, patch in (("base", ""), ("reference", reference)):
        for i in range((args.base_runs or args.runs) if state == "base" else args.runs):
            out = val_dir / f"{state}_run{i + 1}"
            rec = ev.run_tests_in_container(image, patch, hidden, out, args.workers, args.timeout)
            (out / "test_results.json").write_text(json.dumps(rec["tests"], indent=0, sort_keys=True))
            if rec["infra_error"] or rec["stage"] != "tests_ran" or not rec["tests"]:
                raise SystemExit(f"validation run failed ({state} #{i + 1}): stage={rec['stage']} "
                                 f"infra={rec['infra_error']} exit={rec['pytest_exit_code']}")
            runs[state].append(rec["tests"])
            counts: dict[str, int] = {}
            for s in rec["tests"].values():
                counts[s] = counts.get(s, 0) + 1
            summary.append({"state": state, "run": i + 1, "pytest_exit_code": rec["pytest_exit_code"],
                            "duration_s": rec["duration_s"], "counts": counts})
            print(json.dumps(summary[-1]), flush=True)

    all_ids = sorted(set().union(*[set(r) for rs in runs.values() for r in rs]))

    def statuses(state: str, tid: str) -> set[str]:
        return {r.get(tid, "missing") for r in runs[state]}

    f2p, p2p, flaky, ref_not_passing = [], [], [], []
    for tid in all_ids:
        b, r = statuses("base", tid), statuses("reference", tid)
        if len(b) > 1 or len(r) > 1:
            flaky.append(tid)
        elif r == {"passed"} and b == {"passed"}:
            p2p.append(tid)
        elif r == {"passed"} and b <= {"failed", "error", "missing"}:
            f2p.append(tid)
        elif r != {"passed"} and r != {"skipped"}:
            ref_not_passing.append(tid)
    # Admission: a functional FAIL_TO_PASS test, a clean reference (no failing test, no collection
    # error), no collection error in any run, and every supplementary test among the targets.
    collection_errors = sorted({tid for rs in runs.values() for r in rs for tid, st in r.items()
                                if st == "error" and tid.startswith("::")})
    sup_modules = {rel[:-3].replace("/", ".") for rel in supplementary}
    sup_ids = [t for t in all_ids if t.split("::")[0].rsplit(".", 1)[0] in sup_modules]
    reasons = []
    if not f2p:
        reasons.append("no FAIL_TO_PASS test")
    if ref_not_passing:
        reasons.append(f"reference state has {len(ref_not_passing)} non-passing test(s)")
    if collection_errors:
        reasons.append(f"collection errors: {collection_errors}")
    if flaky:
        reasons.append(f"{len(flaky)} unstable test(s) (excluded from both lists; allowed but recorded)")
    if supplementary and (not sup_ids or any(t not in f2p and t not in p2p for t in sup_ids)):
        reasons.append("a supplementary acceptance test is not passing with the reference")
    valid = bool(f2p) and not ref_not_passing and not collection_errors and \
        not (supplementary and (not sup_ids or any(t not in f2p and t not in p2p for t in sup_ids)))

    prompt_file = args.prompts_dir / f"{iid}.md"
    prompt = prompt_file.read_text(encoding="utf-8").strip() if prompt_file.exists() else ""

    numstat = [l.split("\t") for l in git(repo, "diff", "--numstat", base, fix, "--", "sqlglot/").splitlines()]
    spec = {
        "instance_id": iid, "image_name": image, "image_id": image_id,
        "FAIL_TO_PASS": f2p, "PASS_TO_PASS": p2p,
        "flaky_excluded": flaky, "reference_not_passing": ref_not_passing,
        "known_failures": sorted(set(flaky) | set(ref_not_passing)),
        "task_version": args.task_version, "supplementary_test_files": supplementary,
        "supplementary_fail_to_pass": [t for t in sup_ids if t in f2p],
        "admission_notes": reasons,
        "hidden_test_files": test_changed, "deleted_test_files": test_deleted,
        "validation": {"runs_per_state": args.runs, "base_runs": args.base_runs or args.runs,
                       "eval_version": ev.EVAL_VERSION, "summary": summary, "valid": valid,
                       "reference_clean": not ref_not_passing, "leak_check": leak},
        "timings": timings,
    }
    (hidden / "spec.json").write_text(json.dumps(spec, indent=1))

    task = {
        "instance_id": iid, "repo": "tobymao/sqlglot", "repo_url": REPO_URL, "pr_number": args.pr, "member_prs": member_prs or [args.pr], "kind": "composite" if args.window else "single",
        "pr_subject": subject, "fix_commit": fix, "base_commit": base, "fix_commit_date": date,
        "image_name": image, "base_image": args.base_image,
        "problem_statement": prompt, "prompt_status": "present" if prompt else "missing",
        "task_version": args.task_version,
        "allowed_patch_paths": list(ev.ALLOWED_PREFIXES),
        "strata": {"src_files": [n[2] for n in numstat],
                   "src_lines_changed": sum(int(n[0]) + int(n[1]) for n in numstat if n[0] != "-"),
                   "n_fail_to_pass": len(f2p), "n_pass_to_pass": len(p2p)},
    }
    args.tasks_dir.mkdir(parents=True, exist_ok=True)
    (args.tasks_dir / f"{iid}.json").write_text(json.dumps(task, indent=1))
    print(json.dumps({"instance_id": iid, "valid": valid, "n_f2p": len(f2p), "n_p2p": len(p2p),
                      "flaky": len(flaky), "reference_not_passing": len(ref_not_passing),
                      "image_build_s": timings["image_build_s"]}))
    if not valid:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
