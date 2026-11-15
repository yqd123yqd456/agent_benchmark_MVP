#!/usr/bin/env python3
"""Write the agent-facing dataset (JSON lines) from task instance files and prompt files.

Only public fields are written. Hidden tests, FAIL_TO_PASS/PASS_TO_PASS lists and reference
patches stay under hidden/ and are read by the grader only.

Usage: python tasks/make_dataset.py --name dev --ids sqlglot__pr9088 sqlglot__pr6665
       python tasks/make_dataset.py --name dev            # all instances
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True, help="dataset name -> dataset/<name>/test.jsonl")
    ap.add_argument("--ids", nargs="*", help="instance ids (default: all)")
    args = ap.parse_args()
    inst_dir, prompt_dir = ROOT / "tasks" / "instances", ROOT / "tasks" / "prompts"
    ids = args.ids or sorted(p.stem for p in inst_dir.glob("*.json"))
    out = ROOT / "dataset" / args.name
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "test.jsonl", "w", encoding="utf-8", newline="\n") as f:
        for iid in ids:
            task = json.loads((inst_dir / f"{iid}.json").read_text())
            prompt = (prompt_dir / f"{iid}.md").read_text(encoding="utf-8").strip()
            if not prompt:
                raise SystemExit(f"empty prompt for {iid}")
            f.write(json.dumps({"instance_id": iid, "problem_statement": prompt, "image_name": task["image_name"],
                                "repo": task["repo"], "base_commit": task["base_commit"]}) + "\n")
    print(f"wrote {len(ids)} instances to {out / 'test.jsonl'}")


if __name__ == "__main__":
    main()
