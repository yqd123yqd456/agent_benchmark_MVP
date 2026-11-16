#!/usr/bin/env python3
"""Run tasks/prompts/<T>.examples.json against <patch> applied in the task image.

Usage: run_examples.py <T> <patch>
Uses the runner of tasks/verify_prompt_examples.py (fresh container, no network).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tasks"))
import verify_prompt_examples as v  # noqa: E402

T, patch = sys.argv[1], sys.argv[2]
ex = json.loads((ROOT / "tasks/prompts" / f"{T}.examples.json").read_text())
img = "sqlglot-bench:pr" + T.split("pr")[-1]
res = v.run(img, ex, Path(patch).read_text())
n = k = 0
for e, r in zip(ex, res):
    ok = r == e["expected"]
    bug = not e.get("holds_on_base")
    n += bug
    k += bug and ok
    print("PASS" if ok else "FAIL", "bug " if bug else "keep", "|", r[:160])
print(f"bug examples passing: {k}/{n}")
