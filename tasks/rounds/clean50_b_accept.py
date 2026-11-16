#!/usr/bin/env python3
"""Acceptance pass over the selected clean50 batch-B tasks (run after selection was frozen).

Per task: required files; 2 base + 2 reference runs with base failing and reference passing;
hidden material byte-identical to what the upstream clone produces and image leak check
(`build_task.py --image-only`: one commit, clean tree, no pip copy of sqlglot; hidden tests and the
reference patch are never in the image); prompt examples executed again; prompt hygiene (no diff
text, no path of a file changed by the reference patch); cheap grader cases without a fix
(`eval/selfcheck.py --quick`: empty / whitespace / test-only / non-diff / out-of-scope patches are
never resolved).
Writes validation/clean50_b/acceptance.json.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ids = [l.strip() for l in (ROOT / "tasks/rounds/clean50_b.txt").read_text().splitlines() if l.strip()]
out = []
for iid in ids:
    pr = iid.split("pr")[1]
    r = {"instance_id": iid, "problems": []}
    P = r["problems"]
    files = [f"tasks/prompts/{iid}.md", f"tasks/prompts/{iid}.examples.json", f"tasks/instances/{iid}.json",
             f"hidden/{iid}/spec.json", f"hidden/{iid}/tests.tar", f"hidden/{iid}/reference.patch",
             f"validation/clean50_b/notes/pr{pr}.json", f"validation/clean50_b/sources/pr{pr}.md"]
    for f in files:
        if not (ROOT / f).is_file() or (ROOT / f).stat().st_size == 0:
            P.append(f"missing or empty: {f}")
    if P:
        out.append(r)
        print(iid, P, flush=True)
        continue
    examples = json.loads((ROOT / files[1]).read_text())
    spec = json.loads((ROOT / files[3]).read_text())
    inst = json.loads((ROOT / files[2]).read_text())
    prompt = (ROOT / files[0]).read_text(encoding="utf-8")
    runs = spec["validation"]["summary"]
    r["base_runs"] = sum(x["state"] == "base" for x in runs)
    r["reference_runs"] = sum(x["state"] == "reference" for x in runs)
    r["n_f2p"], r["n_examples"], r["prompt_words"] = len(spec["FAIL_TO_PASS"]), len(examples), len(prompt.split())
    if r["base_runs"] < 2 or r["reference_runs"] < 2:
        P.append("fewer than 2 base/reference runs")
    if any(x["pytest_exit_code"] != 0 for x in runs if x["state"] == "reference") or spec["reference_not_passing"]:
        P.append("reference not clean")
    if any(x["pytest_exit_code"] == 0 for x in runs if x["state"] == "base"):
        P.append("a base run passed completely")
    if inst.get("problem_statement", "").strip() != prompt.strip():
        P.append("instance problem_statement differs from the prompt file")
    if "diff --git" in prompt or re.search(r"^[-+]{3} [ab]/", prompt, re.M):
        P.append("prompt contains diff text")
    ref_files = re.findall(r"^diff --git a/(\S+)", (ROOT / files[5]).read_text(), re.M)
    named = [f for f in ref_files if f in prompt or f.split("/")[-1] in prompt]
    r["prompt_names_fix_files"] = named
    if named:
        P.append(f"prompt names a file changed by the reference patch: {named}")
    p = subprocess.run([sys.executable, "tasks/build_task.py", "--repo-dir", ".cache/sqlglot", "--pr", pr, "--image-only",
                        "--build-dir", ".build_clean50_b"], capture_output=True, text=True, cwd=ROOT)
    r["hidden_material_matches_upstream_and_leak_check"] = p.returncode == 0 and '"hidden_material_matches": true' in p.stdout
    if not r["hidden_material_matches_upstream_and_leak_check"]:
        P.append(f"--image-only check failed: {(p.stdout + p.stderr)[-200:]}")
    p = subprocess.run([sys.executable, "tasks/verify_prompt_examples.py", "--instance-id", iid], capture_output=True, text=True, cwd=ROOT)
    ok = sum(l.startswith("OK") for l in p.stdout.splitlines())
    bad = sum(l.startswith("FAIL") for l in p.stdout.splitlines())
    r["examples_reverified"] = f"{ok}/{ok + bad}"
    r["bug_examples"] = sum(not e.get("holds_on_base") for e in examples)
    r["holds_on_base_examples"] = sum(bool(e.get("holds_on_base")) for e in examples)
    if bad or ok != len(examples) or p.returncode != 0:
        P.append(f"example re-check: {ok} OK, {bad} FAIL, exit {p.returncode}")
    if not r["bug_examples"]:
        P.append("no example that fails on the base state")
    q = subprocess.run([sys.executable, "eval/selfcheck.py", "--instance-id", iid, "--quick", "--out-dir",
                        "validation/clean50_b/selfcheck_quick"], capture_output=True, text=True, cwd=ROOT)
    last = q.stdout.strip().splitlines()[-1] if q.stdout.strip() else ""
    r["no_fix_patches_rejected"] = last
    if q.returncode != 0:
        P.append(f"quick grader self-check failed: {last}")
    out.append(r)
    print(iid, "OK" if not P else P, r["examples_reverified"], last, flush=True)
(ROOT / "validation/clean50_b/acceptance.json").write_text(json.dumps(out, indent=1) + "\n")
print("accepted", sum(not r["problems"] for r in out), "of", len(out))
