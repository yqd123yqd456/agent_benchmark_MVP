#!/usr/bin/env python3
"""Check that the examples quoted in a task prompt are true, by running them.

Each task may have `tasks/prompts/<id>.examples.json`: a list of
  {"code": "<python statements; the last expression's value is printed>", "expected": "<text>",
   "holds_on_base": false}
Every example is executed twice in fresh containers of the task image (no network):
  * on the base state      -> the result must NOT equal `expected` (the problem is real), unless the
                              example is marked `holds_on_base` (behaviour the prompt says must be kept);
  * with the reference fix -> the result must equal `expected` (the prompt states the fixed behaviour).
An exception counts as the result "<ExceptionType>". Results are stored next to the hidden material.

Usage: python tasks/verify_prompt_examples.py --instance-id sqlglot__pr8762 [...]
"""
import argparse
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

RUNNER = r'''
import ast, json, sys
out = []
for ex in json.load(open("/tmp/examples.json")):
    try:
        tree = ast.parse(ex["code"])
        last = tree.body.pop()
        env = {}
        exec(compile(tree, "<example>", "exec"), env)
        value = eval(compile(ast.Expression(last.value), "<example>", "eval"), env)
        out.append(str(value))
    except Exception as e:
        out.append(f"<{type(e).__name__}>")
print("RESULT" + json.dumps(out))
'''


def run(image: str, examples: list[dict], patch: str | None) -> list[str]:
    script = "cd /testbed && cat > /tmp/in.json && python - <<'PY'\nimport json\nd=json.load(open('/tmp/in.json'))\n" \
             "open('/tmp/examples.json','w').write(json.dumps(d['examples']))\nopen('/tmp/ref.patch','w').write(d['patch'] or '')\n" \
             "open('/tmp/runner.py','w').write(d['runner'])\nPY\n"
    if patch:
        script += "git apply --whitespace=nowarn /tmp/ref.patch && "
    script += "python /tmp/runner.py 2>/dev/null"
    p = subprocess.run(["docker", "run", "--rm", "-i", "--network", "none", image, "bash", "-c", script],
                       input=json.dumps({"examples": examples, "patch": patch, "runner": RUNNER}),
                       capture_output=True, text=True, timeout=300)
    line = next((l for l in p.stdout.splitlines() if l.startswith("RESULT")), None)
    if line is None:
        raise SystemExit(f"example runner failed in {image}: {p.stderr[-500:]}")
    return json.loads(line[len("RESULT"):])


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--instance-id", nargs="+", required=True)
    args = ap.parse_args()
    bad = 0
    for iid in args.instance_id:
        ex_path = ROOT / "tasks" / "prompts" / f"{iid}.examples.json"
        hidden = ROOT / "hidden" / iid
        spec = json.loads((hidden / "spec.json").read_text())
        examples = json.loads(ex_path.read_text())
        base = run(spec["image_name"], examples, None)
        ref = run(spec["image_name"], examples, (hidden / "reference.patch").read_text())
        rows = []
        for ex, b, r in zip(examples, base, ref):
            # "holds_on_base": the prompt states behaviour that must be preserved, not the bug itself
            ok = (r == ex["expected"]) and ((b == ex["expected"]) == bool(ex.get("holds_on_base")))
            bad += not ok
            rows.append({"code": ex["code"], "expected": ex["expected"], "base": b, "reference": r, "ok": ok})
            print(f"{'OK  ' if ok else 'FAIL'} {iid} | base: {b[:70]!r} | ref==expected: {r == ex['expected']}"
                  + ("" if ok else f"\n      expected: {ex['expected']!r}\n      ref     : {r!r}"))
        (hidden / "prompt_examples_check.json").write_text(json.dumps(rows, indent=1))
    raise SystemExit(1 if bad else 0)


if __name__ == "__main__":
    main()
