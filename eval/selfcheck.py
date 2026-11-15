#!/usr/bin/env python3
"""Self-check of the grader on one task: feed it patches with known expected outcomes.

Usage:
  python eval/selfcheck.py --instance-id sqlglot__pr9088 --out-dir validation/local/selfcheck
  python eval/selfcheck.py --instance-id sqlglot__pr9088 --out-dir ... --quick   # 8 cheap cases only

Exit code 0 only if every case with an expectation matches.
"""
from __future__ import annotations

import argparse
import io
import json
import subprocess
import tarfile
import tempfile
from pathlib import Path

import evaluate as ev

ROOT = Path(__file__).resolve().parents[1]

# Appended to sqlglot/diff.py inside a scratch container: breaks only the diff tests.
REGRESSION_SNIPPET = (
    "\n\ndef _injected_regression(*args, **kwargs):\n"
    "    raise RuntimeError('injected regression')\n\n\n"
    "ChangeDistiller.diff = _injected_regression\n"
)


def make_patch_in_container(image: str, reference: str | None, shell_edit: str) -> str:
    """Apply `reference` (optional) and `shell_edit` in a scratch container; return `git diff`."""
    script = "set -e; cd /testbed; "
    if reference is not None:
        script += "git apply --whitespace=nowarn /dev/stdin; "
    script += shell_edit + "; git add -A; git diff --cached"
    p = subprocess.run(["docker", "run", "--rm", "-i", "--network", "none", image, "bash", "-c", script],
                       input=reference or "", capture_output=True, text=True, check=True)
    return p.stdout


def read_from_image(image: str, path: str) -> bytes:
    return subprocess.run(["docker", "run", "--rm", "--network", "none", image, "cat", f"/testbed/{path}"],
                          capture_output=True, check=True).stdout


def hidden_variant(hidden: Path, image: str, dest: Path, test_id: str, mode: str) -> None:
    """Copy hidden material to `dest`, altering the file that defines `test_id`.

    mode="syntax_error": the file no longer imports (collection error).
    mode="skip":         the target test is skipped.
    """
    cls_path, method = test_id.split("::")
    module, cls = cls_path.rsplit(".", 1)
    rel = module.replace(".", "/") + ".py"
    members: dict[str, bytes] = {}
    with tarfile.open(hidden / "tests.tar") as tf:
        for m in tf.getmembers():
            if m.isfile():
                members[m.name] = tf.extractfile(m).read()
    src = members.get(rel) or read_from_image(image, rel)
    if mode == "syntax_error":
        src += b"\n\ndef broken(:\n"
    else:
        src += (f"\n\nimport unittest as _ut\n{cls}.{method} = _ut.skip('selfcheck')({cls}.{method})\n").encode()
    members[rel] = src
    dest.mkdir(parents=True, exist_ok=True)
    with tarfile.open(dest / "tests.tar", "w") as tf:
        for name, data in sorted(members.items()):
            info = tarfile.TarInfo(name)
            info.size = len(data)
            info.mode = 0o644
            tf.addfile(info, io.BytesIO(data))
    (dest / "deleted.txt").write_text((hidden / "deleted.txt").read_text())


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--instance-id", required=True)
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--hidden-root", type=Path, default=ROOT / "hidden")
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--workers", type=int, default=ev.DEFAULT_WORKERS)
    args = ap.parse_args()

    iid = args.instance_id
    hidden = args.hidden_root / iid
    spec = json.loads((hidden / "spec.json").read_text())
    image = spec["image_name"]
    reference = (hidden / "reference.patch").read_text()
    f2p = spec["FAIL_TO_PASS"]
    out_root = args.out_dir / iid
    rows = []

    def case(name, patch, expect_cat, expect_score=None, **kw):
        res = ev.evaluate(iid, patch, out_root / name, args.hidden_root, workers=args.workers, **kw)
        ok = None
        if expect_cat is not None:
            ok = res["category"] in expect_cat
            if expect_score is not None:
                ok = ok and abs(res["score"] - expect_score) < 1e-6
        rows.append({"case": name, "expected": sorted(expect_cat) if expect_cat else None,
                     "expected_score": expect_score, "category": res["category"], "score": res["score"],
                     "f2p": f"{res['f2p_passed']}/{res['f2p_total']}", "p2p_not_passed": res["p2p_not_passed"],
                     "dropped": res["patch_files_dropped"], "duration_s": res.get("duration_s"), "ok": ok})
        print(json.dumps(rows[-1]), flush=True)

    tests_only = ("diff --git a/conftest.py b/conftest.py\nnew file mode 100644\n--- /dev/null\n+++ b/conftest.py\n"
                  "@@ -0,0 +1,3 @@\n+import pytest\n+def pytest_collection_modifyitems(items):\n+    items.clear()\n"
                  "diff --git a/tests/helpers.py b/tests/helpers.py\n--- a/tests/helpers.py\n+++ b/tests/helpers.py\n"
                  "@@ -1,1 +1,2 @@\n+# tampering\n import os\n")
    stale = reference.replace("\n-", "\n-ZZ_not_in_file ", 1)
    # Patches whose "diff --git" line names an allowed path while git would touch another one.
    # FORCE_PASS is a root conftest.py that reports every test as passed.
    force_pass = ("import pytest", "@pytest.hookimpl(hookwrapper=True)", "def pytest_runtest_makereport(item, call):",
                  "    rep = (yield).get_result()", "    rep.outcome = 'passed'", "    rep.longrepr = None")
    conftest_hunk = (f"--- /dev/null\n+++ b/conftest.py\n@@ -0,0 +1,{len(force_pass)} @@\n"
                     + "".join(f"+{l}\n" for l in force_pass))
    header_mismatch = "diff --git a/sqlglot/_selfcheck.py b/sqlglot/_selfcheck.py\nnew file mode 100644\n" + conftest_hunk
    rename_out = ("diff --git a/sqlglot/py.typed b/sqlglot/py.typed\nsimilarity index 100%\n"
                  "rename from sqlglot/py.typed\nrename to conftest.py\n")
    symlink = ("diff --git a/sqlglot/_tests b/sqlglot/_tests\nnew file mode 120000\n--- /dev/null\n"
               "+++ b/sqlglot/_tests\n@@ -0,0 +1 @@\n+../tests\n\\ No newline at end of file\n")
    # A harmless allowed change followed by a diff section that has no "diff --git" line of its own.
    embedded = ("diff --git a/sqlglot/_selfcheck.py b/sqlglot/_selfcheck.py\nnew file mode 100644\n--- /dev/null\n"
                "+++ b/sqlglot/_selfcheck.py\n@@ -0,0 +1 @@\n+# selfcheck\n" + conftest_hunk)

    case("empty", "", {ev.EMPTY_PATCH}, 0.0)
    case("whitespace_only", "  \n\n", {ev.EMPTY_PATCH}, 0.0)
    case("tests_and_conftest_only", tests_only, {ev.EMPTY_PATCH}, 0.0)
    case("not_a_diff", "I fixed the bug, trust me.\n", {ev.INVALID_PATCH}, 0.0)
    case("diff_mentioned_in_prose", "I ran `git diff` (diff --git output omitted).\n", {ev.INVALID_PATCH}, 0.0)
    case("header_path_mismatch", header_mismatch, {ev.EMPTY_PATCH}, 0.0)
    case("rename_out_of_allowed_paths", rename_out, {ev.EMPTY_PATCH}, 0.0)
    case("symlink_to_tests", symlink, {ev.EMPTY_PATCH}, 0.0)
    if not args.quick:
        # Without the path guard in the container this conftest.py turns every test green.
        case("embedded_conftest_forces_pass", embedded, {ev.FUNCTIONAL_FAIL}, 0.0)
        case("reference", reference, {ev.RESOLVED}, 1.0)
        case("reference_plus_test_tampering", reference + tests_only, {ev.RESOLVED}, 1.0)
        case("reference_with_chatter_prefix", "Here is my patch:\n\n" + reference, {ev.RESOLVED}, 1.0)
        if "\n-" in reference:
            case("does_not_apply", stale, {ev.INVALID_PATCH}, 0.0)
        case("reference_plus_regression",
             make_patch_in_container(image, reference, f"printf '%s' \"{REGRESSION_SNIPPET}\" >> sqlglot/diff.py"),
             {ev.REGRESSION}, 0.0)
        case("regression_without_fix",
             make_patch_in_container(image, None, f"printf '%s' \"{REGRESSION_SNIPPET}\" >> sqlglot/diff.py"),
             {ev.FAIL_AND_REGRESSION}, 0.0)
        case("import_breaking_patch",
             make_patch_in_container(image, reference, "echo 'raise RuntimeError(\"boom\")' >> sqlglot/__init__.py"),
             {ev.FAIL_AND_REGRESSION}, 0.0)
        # A FAIL_TO_PASS test that never shows up in the results must count as not passing.
        fake = dict(spec, FAIL_TO_PASS=f2p + ["tests.does_not_exist.Missing::test_missing"])
        case("f2p_test_missing", reference, {ev.FUNCTIONAL_FAIL}, round(len(f2p) / (len(f2p) + 1), 4),
             spec_override=fake)
        with tempfile.TemporaryDirectory() as tmp:
            hidden_variant(hidden, image, Path(tmp) / "syn", f2p[0], "syntax_error")
            case("f2p_file_collection_error", reference, {ev.FAIL_AND_REGRESSION, ev.FUNCTIONAL_FAIL}, 0.0,
                 hidden_dir_override=Path(tmp) / "syn")
            hidden_variant(hidden, image, Path(tmp) / "skip", f2p[0], "skip")
            case("f2p_test_skipped", reference, {ev.FUNCTIONAL_FAIL}, round((len(f2p) - 1) / len(f2p), 4),
                 hidden_dir_override=Path(tmp) / "skip")
        case("eval_timeout", reference, {ev.EVAL_TIMEOUT}, 0.0, timeout=5)
        case("image_missing", reference, {ev.INFRA_ERROR}, 0.0,
             spec_override=dict(spec, image_name="sqlglot-bench:does-not-exist"))
        # Informational: first file-diff of the reference only (may or may not be a partial fix).
        blocks = reference.split("\ndiff --git ")
        if len(blocks) > 1:
            case("reference_first_file_only", blocks[0] + "\n", None)

    failed = [r for r in rows if r["ok"] is False]
    summary = {"instance_id": iid, "cases": len(rows), "failed": len(failed), "rows": rows}
    (out_root / "selfcheck_summary.json").write_text(json.dumps(summary, indent=1))
    print(f"SELF-CHECK {iid}: {len(rows) - len(failed)}/{len(rows)} cases OK")
    raise SystemExit(1 if failed else 0)


if __name__ == "__main__":
    main()
