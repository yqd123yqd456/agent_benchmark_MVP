#!/usr/bin/env python3
"""Grade one model patch for one task in a fresh, network-less container.

The grader never reuses the agent's container. It starts a new container from the task
image, applies the (filtered) patch, overwrites the test files with the hidden versions,
runs the test suite and compares per-test results with the task's FAIL_TO_PASS and
PASS_TO_PASS lists.

Usage:
  python eval/evaluate.py --instance-id sqlglot__pr9088 --patch-file model.patch --out-dir results/x
  python eval/evaluate.py --instance-id sqlglot__pr9088 --reference --out-dir results/ref
  python eval/evaluate.py --instance-id sqlglot__pr9088 --empty --out-dir results/empty
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import tempfile
import time
import uuid
import xml.etree.ElementTree as ET
from pathlib import Path

EVAL_VERSION = "1.4"  # 1.1 path guards; 1.2 configurable, recorded CPU/memory limits; 1.3 three stress tests excluded;
# 1.4 any failing/erroring test outside the task's recorded lists and known-failure allowlist blocks "resolved"
# Stress/performance tests that take ~45% of the suite's CPU time (measured on PR 9088: 36 s, 33 s, 8 s
# of 173 s). They are never run and never counted as FAIL_TO_PASS or PASS_TO_PASS.
EXCLUDED_TESTS = {
    "tests.test_executor.TestExecutor::test_execute_tpcds": "tests/test_executor.py::TestExecutor::test_execute_tpcds",
    "tests.test_parser.TestParser::test_max_nodes": "tests/test_parser.py::TestParser::test_max_nodes",
    "tests.test_generator.TestGenerator::test_generator_memory": "tests/test_generator.py::TestGenerator::test_generator_memory",
}
ROOT = Path(__file__).resolve().parents[1]
CONTAINER_SCRIPT = Path(__file__).with_name("container_eval.sh")
ALLOWED_PREFIXES = ("sqlglot/",)  # model changes outside these paths are discarded
DEFAULT_WORKERS = 4
DEFAULT_TIMEOUT = 900  # seconds for the pytest run inside the container

# Categories. Exactly one per graded run.
RESOLVED = "resolved"
FUNCTIONAL_FAIL = "functional_fail"            # some FAIL_TO_PASS test not passing, no regression
REGRESSION = "regression"                      # FAIL_TO_PASS all pass, some PASS_TO_PASS not passing
FAIL_AND_REGRESSION = "fail_and_regression"    # both
EMPTY_PATCH = "empty_patch"                    # nothing to apply (after filtering)
INVALID_PATCH = "invalid_patch"                # non-empty patch that does not apply
EVAL_TIMEOUT = "eval_timeout"                  # test run exceeded the time limit
INFRA_ERROR = "infra_error"                    # grader/container problem, not attributable to the model
MODEL_FAILURES = {FUNCTIONAL_FAIL, REGRESSION, FAIL_AND_REGRESSION, EMPTY_PATCH, INVALID_PATCH, EVAL_TIMEOUT}


def docker(*args: str, timeout: int | None = None, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["docker", *args], capture_output=True, text=True, timeout=timeout, check=check)


_HEADER_PATH = re.compile(r"(?m)^(?:--- |\+\+\+ |rename from |rename to |copy from |copy to )(.+)$")
_SYMLINK_MODE = re.compile(r"(?m)^(?:new file mode|new mode) 120000$")


def _allowed(path: str) -> bool:
    return path.startswith(ALLOWED_PREFIXES) and ".." not in path.split("/")


def _block_paths(block: str, a: str, b: str) -> set[str]:
    """Every path named in the header of one "diff --git" block (the part before its first hunk).

    `git apply` takes the target from the "---"/"+++" and rename/copy lines, not from the
    "diff --git" line, so all of them have to be checked.
    """
    header = re.split(r"(?m)^(?:@@ |GIT binary patch$|Binary files )", block, maxsplit=1)[0]
    paths = {a, b}
    for m in _HEADER_PATH.finditer(header):
        line, p = m.group(0), m.group(1).split("\t")[0].strip()
        if p == "/dev/null":
            continue
        if line.startswith(("--- ", "+++ ")) and p.startswith(("a/", "b/")):
            p = p[2:]
        paths.add(p)
    return paths


def filter_patch(patch: str) -> tuple[str, list[str], list[str]]:
    """Keep only per-file diffs that touch nothing outside ALLOWED_PREFIXES.

    Returns (filtered_patch, kept_paths, dropped_paths). Text before the first
    "diff --git" header (e.g. chatter printed by the agent) is discarded. A block is dropped
    if any path in its header is outside the allowed paths or if it creates a symlink.

    This is a first pass on the patch text only. A diff section without its own "diff --git"
    line can hide inside a kept block, so the container additionally restricts `git apply` to
    the allowed paths and restores everything else afterwards (see container_eval.sh).
    """
    kept, dropped, out = [], [], []
    blocks = re.split(r"(?m)^(?=diff --git )", patch.replace("\r\n", "\n"))
    for block in blocks:
        m = re.match(r"diff --git a/(.+?) b/(.+?)\n", block)
        if not m:
            continue
        paths = _block_paths(block, m.group(1), m.group(2))
        if all(_allowed(p) for p in paths) and not _SYMLINK_MODE.search(block.split("\n@@ ", 1)[0]):
            kept.append(m.group(2))
            out.append(block if block.endswith("\n") else block + "\n")
        else:
            dropped.extend(sorted(p for p in paths if not _allowed(p)) or [m.group(2)])
    return "".join(out), kept, dropped


def parse_junit(path: Path) -> dict[str, str]:
    """Map test id -> status in {passed, failed, error, skipped}.

    Test id is "<classname>::<name>". A failing subtest marks its parent test as failed
    (pytest >= 9 reports it on the parent <testcase>). If an id appears more than once,
    the worst status wins. Collection errors appear as error entries without a class and
    simply leave the tests of that file absent, which the grader treats as "missing".
    """
    rank = {"passed": 0, "skipped": 1, "failed": 2, "error": 3}
    results: dict[str, str] = {}
    for case in ET.parse(path).getroot().iter("testcase"):
        tid = f"{case.get('classname', '')}::{case.get('name', '')}"
        status = "passed"
        for child in case:
            if child.tag in ("failure", "error", "skipped"):
                s = {"failure": "failed", "error": "error", "skipped": "skipped"}[child.tag]
                if rank[s] > rank[status]:
                    status = s
        if tid not in results or rank[status] > rank[results[tid]]:
            results[tid] = status
    return results


def run_tests_in_container(image: str, patch_text: str, hidden_dir: Path, out_dir: Path,
                           workers: int = DEFAULT_WORKERS, timeout: int = DEFAULT_TIMEOUT,
                           allowed_prefixes: tuple[str, ...] = ALLOWED_PREFIXES, *,
                           cpus: str | None = None, memory: str | None = None,
                           test_paths: list[str] | None = None) -> dict:
    """Run the container part. Returns a raw record; per-test statuses are in record["tests"].

    `allowed_prefixes` is enforced inside the container; pass () to disable the path guard.
    """
    cpus = str(cpus) if cpus is not None else str(max(1, workers))
    out_dir.mkdir(parents=True, exist_ok=True)
    raw_dir = out_dir / "raw"
    if raw_dir.exists():
        shutil.rmtree(raw_dir)
    name = f"sqlglot-bench-eval-{uuid.uuid4().hex[:10]}"
    rec: dict = {"image": image, "stage": "not_started", "tests": {}, "infra_error": None,
                 "timed_out": False, "pytest_exit_code": None, "apply_mode": None,
                 "resources": {"cpus": cpus, "memory": memory, "pytest_workers": workers}}
    t0 = time.time()
    try:
        with tempfile.TemporaryDirectory() as tmp:
            stage_dir = Path(tmp) / "eval"
            (stage_dir / "hidden").mkdir(parents=True)
            (stage_dir / "out").mkdir()
            (stage_dir / "model.patch").write_text(patch_text, encoding="utf-8", newline="\n")
            (stage_dir / "allowed_prefixes.txt").write_text("".join(p + "\n" for p in allowed_prefixes))
            (stage_dir / "excluded_tests.txt").write_text("".join(n + "\n" for n in EXCLUDED_TESTS.values()))
            # Optional restriction of the test run (coverage audits only; never used for scoring).
            (stage_dir / "test_paths.txt").write_text("".join(t + "\n" for t in (test_paths or [])))
            shutil.copy(hidden_dir / "tests.tar", stage_dir / "hidden" / "tests.tar")
            shutil.copy(hidden_dir / "deleted.txt", stage_dir / "hidden" / "deleted.txt")
            (stage_dir / "container_eval.sh").write_bytes(CONTAINER_SCRIPT.read_bytes().replace(b"\r\n", b"\n"))

            limits = (["--cpus", str(cpus)] if cpus else []) + (["--memory", memory] if memory else [])
            docker("run", "-d", "--name", name, "--network", "none", *limits, "-w", "/testbed", image,
                   "sleep", str(timeout + 300), timeout=120)
            docker("cp", str(stage_dir), f"{name}:/eval", timeout=120)
            try:
                p = docker("exec", name, "bash", "/eval/container_eval.sh", str(workers), str(timeout),
                           timeout=timeout + 120, check=False)
                rec["container_exit_code"] = p.returncode
                rec["container_stderr_tail"] = p.stderr[-2000:]
            except subprocess.TimeoutExpired:
                rec["timed_out"] = True
            docker("cp", f"{name}:/eval/out", str(raw_dir), timeout=120, check=False)
    except Exception as e:  # docker not available, image missing, copy failed, ...
        rec["infra_error"] = f"{type(e).__name__}: {str(e)[:500]}"
        if isinstance(e, subprocess.CalledProcessError):
            rec["infra_error"] += f" | stderr: {(e.stderr or '')[-500:]}"
    finally:
        docker("rm", "-f", name, check=False, timeout=120)
    rec["duration_s"] = round(time.time() - t0, 1)

    def read(fname: str) -> str | None:
        f = raw_dir / fname
        return f.read_text(errors="replace").strip() if f.exists() else None

    rec["stage"] = read("stage") or rec["stage"]
    rec["apply_mode"] = read("apply_mode")
    rec["changed_files"] = (read("changed_files.txt") or "").splitlines()
    rec["reverted_files"] = (read("reverted_files.txt") or "").splitlines()
    code = read("pytest_exit_code")
    rec["pytest_exit_code"] = int(code) if code and code.lstrip("-").isdigit() else None
    if rec["pytest_exit_code"] in (124, 137):  # killed by `timeout`
        rec["timed_out"] = True
    junit = raw_dir / "junit.xml"
    if junit.exists():
        try:
            rec["tests"] = parse_junit(junit)
        except ET.ParseError as e:
            rec["junit_parse_error"] = str(e)
    return rec


def grade(rec: dict, f2p: list[str], p2p: list[str], patch_info: dict, known_failures: tuple[str, ...] | list[str] = ()) -> dict:
    """Turn a raw record into a category and a score in [0, 1].

    `known_failures` is the task's explicit allowlist of tests that were not passing (or were
    unstable) when the task was validated. Any other test that fails or errors, including a
    collection error of a whole file, counts as a regression even if it is in neither list
    (e.g. a test that was skipped during validation).
    """
    tests = rec.get("tests", {})
    f2p = [t for t in f2p if t not in EXCLUDED_TESTS]
    p2p = [t for t in p2p if t not in EXCLUDED_TESTS]
    f2p_status = {t: tests.get(t, "missing") for t in f2p}
    p2p_bad = {t: tests.get(t, "missing") for t in p2p if tests.get(t) != "passed"}
    f2p_passed = sum(s == "passed" for s in f2p_status.values())
    listed = set(f2p) | set(p2p) | set(known_failures) | set(EXCLUDED_TESTS)
    unexpected = {t: st for t, st in tests.items() if st in ("failed", "error") and t not in listed}
    result = {
        "eval_version": EVAL_VERSION,
        "category": None, "resolved": False, "score": 0.0,
        "f2p_total": len(f2p), "f2p_passed": f2p_passed, "f2p_status": f2p_status,
        "p2p_total": len(p2p), "p2p_not_passed": len(p2p_bad),
        "p2p_not_passed_sample": dict(sorted(p2p_bad.items())[:50]),
        "tests_reported": len(tests),
        "unexpected_failures": len(unexpected), "unexpected_failures_sample": dict(sorted(unexpected.items())[:50]),
        "score_definition": "fraction of FAIL_TO_PASS tests passing, 0 on any regression; "
                            "this is a share of target tests, not a share of sub-requirements",
        **patch_info,
        **{k: rec.get(k) for k in ("image", "stage", "apply_mode", "changed_files", "pytest_exit_code",
                                   "timed_out", "duration_s", "infra_error", "resources")},
        # Changes outside the allowed paths that got past the text filter and were undone in the container.
        "patch_files_reverted": rec.get("reverted_files") or [],
    }
    stage = rec.get("stage")
    if rec.get("infra_error") or stage in ("not_started", "no_testbed", "dirty_start", "hidden_tests_failed",
                                           "guard_failed"):
        result["category"] = INFRA_ERROR
        result["infra_error"] = rec.get("infra_error") or f"stage={stage}"
    elif stage == "apply_failed":
        result["category"] = INVALID_PATCH
    elif rec.get("timed_out"):
        result["category"] = EVAL_TIMEOUT
    elif not tests or rec.get("pytest_exit_code") not in (0, 1):
        # pytest exit codes: 0 all passed, 1 some failed (also used with collection errors when
        # --continue-on-collection-errors is set). 2-5 mean interrupted/internal/usage/no tests.
        result["category"] = INFRA_ERROR
        result["infra_error"] = f"unexpected pytest outcome (exit={rec.get('pytest_exit_code')}, tests={len(tests)})"
    else:
        f2p_ok = len(f2p) > 0 and f2p_passed == len(f2p)
        p2p_ok = not p2p_bad and not unexpected
        if f2p_ok and p2p_ok:
            result["category"] = RESOLVED
        elif f2p_ok:
            result["category"] = REGRESSION
        elif p2p_ok:
            result["category"] = FUNCTIONAL_FAIL
        else:
            result["category"] = FAIL_AND_REGRESSION
        # Partial credit: fraction of FAIL_TO_PASS tests passing, but only without regressions.
        result["score"] = round(f2p_passed / len(f2p), 4) if (p2p_ok and f2p) else 0.0
    result["resolved"] = result["category"] == RESOLVED
    if result["resolved"]:
        result["score"] = 1.0
    result["is_model_failure"] = result["category"] in MODEL_FAILURES
    if not tests:  # no test run happened: per-test counts would be meaningless
        result.update(p2p_not_passed=None, p2p_not_passed_sample={}, f2p_status={})
    return result


def evaluate(instance_id: str, patch_text: str, out_dir: Path, hidden_root: Path, *,
             workers: int = DEFAULT_WORKERS, timeout: int = DEFAULT_TIMEOUT,
             cpus: str | None = None, memory: str | None = None,
             spec_override: dict | None = None, hidden_dir_override: Path | None = None,
             filter_paths: bool = True, test_paths: list[str] | None = None) -> dict:
    hidden_dir = hidden_dir_override or hidden_root / instance_id
    spec = spec_override or json.loads((hidden_root / instance_id / "spec.json").read_text())
    known = list(spec.get("known_failures") or (spec.get("reference_not_passing", []) + spec.get("flaky_excluded", [])))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "submitted.patch").write_text(patch_text, encoding="utf-8", newline="\n")

    has_diff = re.search(r"(?m)^diff --git ", patch_text.replace("\r\n", "\n")) is not None
    filtered, kept, dropped = filter_patch(patch_text) if filter_paths else (patch_text, [], [])
    patch_info = {"instance_id": instance_id, "patch_files_kept": kept, "patch_files_dropped": dropped,
                  "patch_bytes": len(patch_text)}
    (out_dir / "applied.patch").write_text(filtered, encoding="utf-8", newline="\n")

    if not patch_text.strip() or (has_diff and not filtered.strip()):
        # Nothing to apply: empty submission, or only changes outside the allowed paths.
        result = grade({"stage": "skipped", "tests": {}}, spec["FAIL_TO_PASS"], spec["PASS_TO_PASS"], patch_info)
        result.update(category=EMPTY_PATCH, resolved=False, score=0.0, is_model_failure=True, infra_error=None,
                      image=spec["image_name"])
    elif not has_diff:
        result = grade({"stage": "apply_failed", "tests": {}}, spec["FAIL_TO_PASS"], spec["PASS_TO_PASS"], patch_info)
        result["image"] = spec["image_name"]
    else:
        rec = run_tests_in_container(spec["image_name"], filtered, hidden_dir, out_dir, workers, timeout,
                                     ALLOWED_PREFIXES if filter_paths else (),
                                     cpus=cpus, memory=memory, test_paths=test_paths)
        (out_dir / "test_results.json").write_text(json.dumps(rec["tests"], indent=0, sort_keys=True))
        result = grade(rec, spec["FAIL_TO_PASS"], spec["PASS_TO_PASS"], patch_info, known)
        if test_paths:  # partial run: only FAIL_TO_PASS statuses are meaningful, never a benchmark score
            result.update(partial_test_run=True, resolved=False, category="partial_run_not_a_score")
    result["task_version"] = spec.get("task_version", 1)
    (out_dir / "score.json").write_text(json.dumps(result, indent=2))
    return result


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--instance-id", required=True)
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--patch-file", type=Path)
    src.add_argument("--reference", action="store_true", help="grade the reference patch")
    src.add_argument("--empty", action="store_true", help="grade an empty patch")
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--hidden-root", type=Path, default=ROOT / "hidden")
    ap.add_argument("--workers", type=int, default=DEFAULT_WORKERS)
    ap.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT)
    ap.add_argument("--cpus", help="Docker CPU cap per scoring container")
    ap.add_argument("--memory", help="Docker memory cap per scoring container")
    args = ap.parse_args()
    if args.reference:
        patch = (args.hidden_root / args.instance_id / "reference.patch").read_text()
    elif args.empty:
        patch = ""
    else:
        patch = args.patch_file.read_text(errors="replace")
    result = evaluate(args.instance_id, patch, args.out_dir, args.hidden_root,
                      workers=args.workers, timeout=args.timeout, cpus=args.cpus, memory=args.memory)
    print(json.dumps({k: result[k] for k in ("instance_id", "category", "resolved", "score", "f2p_passed",
                                             "f2p_total", "p2p_not_passed", "p2p_total", "duration_s")}))


if __name__ == "__main__":
    main()
