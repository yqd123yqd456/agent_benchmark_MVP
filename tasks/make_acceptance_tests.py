#!/usr/bin/env python3
"""Turn verified prompt examples into supplementary hidden acceptance tests for given parts.

Only for sub-requirements that (a) are stated in the task prompt and (b) the upstream tests do
not enforce (see tasks/coverage_audit.py). Each generated test executes one example quoted in the
prompt and compares the result with the output the prompt states. Only examples that were checked
by execution to fail on the start state and to hold with the reference are used, so each test is
a FAIL_TO_PASS test. The requirement basis of every assertion is therefore the prompt text itself.

Usage: python tasks/make_acceptance_tests.py --instance-id sqlglot__w6987_6991 --parts 1 2 --reason "..."
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

TEMPLATE = '''"""Supplementary acceptance tests for {iid} (benchmark-authored, not from upstream).

Each test runs an example that is quoted in the task prompt and compares the result with the
output stated there. See tasks/acceptance/{iid}/README.md for the requirement basis.
"""
import ast
import unittest

EXAMPLES = {examples!r}


def run_example(code):
    tree = ast.parse(code)
    last = tree.body.pop()
    env = {{}}
    exec(compile(tree, "<example>", "exec"), env)
    return str(eval(compile(ast.Expression(last.value), "<example>", "eval"), env))


class TestPromptAcceptance(unittest.TestCase):
{methods}

if __name__ == "__main__":
    unittest.main()
'''


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--instance-id", required=True)
    ap.add_argument("--parts", type=int, nargs="+", required=True)
    ap.add_argument("--reason", required=True)
    args = ap.parse_args()
    iid = args.instance_id
    examples = json.loads((ROOT / "tasks/prompts" / f"{iid}.examples.json").read_text())
    checks = json.loads((ROOT / "hidden" / iid / "prompt_examples_check.json").read_text())
    chosen: dict[int, list[dict]] = {}
    for ex, chk in zip(examples, checks):
        if ex.get("part") in args.parts and not ex.get("holds_on_base") and chk["ok"] \
                and chk["base"] != ex["expected"] and chk["reference"] == ex["expected"]:
            chosen.setdefault(ex["part"], []).append({"code": ex["code"], "expected": ex["expected"]})
    missing = [p for p in args.parts if p not in chosen]
    if missing:
        raise SystemExit(f"no discriminative verified example for part(s) {missing}")
    methods = []
    for part in sorted(chosen):
        methods.append(f"    def test_part_{part}(self):\n        for ex in EXAMPLES[{part}]:\n"
                       f"            with self.subTest(code=ex[\"code\"]):\n"
                       f"                self.assertEqual(run_example(ex[\"code\"]), ex[\"expected\"])\n")
    out = ROOT / "tasks/acceptance" / iid / "tests"
    out.mkdir(parents=True, exist_ok=True)
    (out / "test_bench_acceptance.py").write_text(TEMPLATE.format(iid=iid, examples=chosen, methods="\n".join(methods)))
    readme = [f"# Supplementary acceptance tests: {iid}", "", f"Reason: {args.reason}", "",
              "These tests are added to the hidden tests only (never to the agent image). Every assertion",
              "re-runs an example that the task prompt quotes and compares it with the output the prompt states.", "",
              "| Part | Example | Stated output | Result on start state | Result with reference |", "|---|---|---|---|---|"]
    for ex, chk in zip(examples, checks):
        if ex.get("part") in chosen and {"code": ex["code"], "expected": ex["expected"]} in chosen[ex["part"]]:
            code = ex["code"].splitlines()[-1].replace("|", "\\|")
            readme.append(f"| {ex['part']} | `{code[:110]}` | `{ex['expected'][:70]}` | `{chk['base'][:50]}` | `{chk['reference'][:50]}` |")
    (out.parent / "README.md").write_text("\n".join(readme) + "\n")
    print(f"{iid}: wrote {sum(len(v) for v in chosen.values())} assertions for parts {sorted(chosen)}")


if __name__ == "__main__":
    main()
