#!/usr/bin/env python3
"""Functional coverage audit for four clean50-A tasks (no model, no API).

For each task: a patch that fixes only the publicly quoted example or leaves out one required
boundary must be rejected, and (for two tasks) a valid fix written differently from the
reference must be accepted. Every patch is graded by the real grader in a fresh container.

Usage: python tasks/clean50_a_coverage_audit.py
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "eval"))
import evaluate as ev  # noqa: E402

OUT = ROOT / "validation/clean50_a/coverage"


def patch_from_edit(image: str, py_edit: str) -> str:
    """Run a Python edit script in a scratch container of the task image and return `git diff`."""
    script = "cd /testbed && cat > /tmp/edit.py && python /tmp/edit.py && git add -A && git diff --cached"
    p = subprocess.run(["docker", "run", "--rm", "-i", "--network", "none", image, "bash", "-c", script],
                       input=py_edit, capture_output=True, text=True, timeout=180)
    if p.returncode != 0 or not p.stdout.strip():
        raise RuntimeError(f"edit failed: {p.stderr[-400:]}")
    return p.stdout


def drop_file_block(patch: str, path: str) -> str:
    blocks = re.split(r"(?m)^(?=diff --git )", patch)
    return "".join(b for b in blocks if not b.startswith(f"diff --git a/{path} "))


def insert_before(path: str, anchor: str, text: str) -> str:
    return (f"p={path!r}\ns=open(p).read()\na={anchor!r}\nassert s.count(a)==1, (p, s.count(a))\n"
            f"open(p,'w').write(s.replace(a, {text!r}+a))\n")


def insert_after(path: str, anchor: str, text: str) -> str:
    return (f"p={path!r}\ns=open(p).read()\na={anchor!r}\nassert s.count(a)==1, (p, s.count(a))\n"
            f"open(p,'w').write(s.replace(a, a+{text!r}))\n")


A7597 = ('                subquery.set("pivots", self._parse_pivots())\n', )
CASES = [
    # --- A1 easy -------------------------------------------------------------------------
    ("sqlglot__pr7597", "omits_boundary_only_first_join", "rejected",
     "parses a single JOIN after the parenthesized subquery, not a chain of joins",
     lambda ref: insert_after("sqlglot/parser.py", A7597[0],
                              "            if joins:\n                join = self._parse_join()\n                if join:\n"
                              "                    subquery.append(\"joins\", join)\n")),
    ("sqlglot__pr7597", "alternative_valid_fix", "accepted",
     "explicit loop over single-join parsing instead of the reference's iterator helper",
     lambda ref: insert_after("sqlglot/parser.py", A7597[0],
                              "            while joins:\n                join = self._parse_join()\n                if not join:\n"
                              "                    break\n                subquery.append(\"joins\", join)\n")),
    # --- A2 easy -------------------------------------------------------------------------
    ("sqlglot__pr6884", "only_public_example_cross_apply", "rejected",
     "adds ON TRUE only for CROSS APPLY (the quoted example); OUTER APPLY is left unfixed",
     lambda ref: insert_before("sqlglot/dialects/postgres.py", "        TYPE_MAPPING = {\n            **generator.Generator.TYPE_MAPPING,\n            exp.DataType.Type.TINYINT: \"SMALLINT\",",
                               "        def lateral_sql(self, expression: exp.Lateral) -> str:\n            sql = super().lateral_sql(expression)\n"
                               "            if expression.args.get(\"cross_apply\"):\n                sql = f\"{sql} ON TRUE\"\n            return sql\n\n")),
    # --- A2 mid --------------------------------------------------------------------------
    ("sqlglot__pr7778", "omits_boundary_presto_trino_keep_function", "rejected",
     "reference without the Presto generator entry: Presto/Trino would write a CAST instead of keeping the function",
     lambda ref: drop_file_block(ref, "sqlglot/generators/presto.py")),
    ("sqlglot__pr7778", "alternative_valid_fix", "accepted",
     "different expression class name, string-built CAST and a lambda for Presto instead of rename_func",
     lambda ref: (insert_before("sqlglot/expressions/temporal.py", "class ParseDatetime(Expression, Func):",
                                "class FromIso8601Date(Expression, Func):\n    _sql_names = [\"FROM_ISO8601_DATE\"]\n\n\n")
                  + insert_before("sqlglot/generator.py", "    def fromiso8601timestamp_sql(self, expression: exp.FromISO8601Timestamp) -> str:",
                                  "    def fromiso8601date_sql(self, expression: exp.Expr) -> str:\n"
                                  "        return f\"CAST({self.sql(expression, 'this')} AS DATE)\"\n\n")
                  + insert_before("sqlglot/generators/presto.py", "        exp.FromISO8601Timestamp: rename_func(\"FROM_ISO8601_TIMESTAMP\"),",
                                  "        exp.FromIso8601Date: lambda self, e: self.func(\"FROM_ISO8601_DATE\", e.this),\n"))),
    # --- A1 mid --------------------------------------------------------------------------
    ("sqlglot__pr7514", "omits_boundary_starrocks", "rejected",
     "reference without the StarRocks part: only Doris accepts the two-argument form",
     lambda ref: drop_file_block(ref, "sqlglot/parsers/starrocks.py")),
]


def main() -> None:
    rows = []
    for iid, name, expect, what, make in CASES:
        spec = json.loads((ROOT / "hidden" / iid / "spec.json").read_text())
        ref = (ROOT / "hidden" / iid / "reference.patch").read_text()
        row = {"instance_id": iid, "case": name, "expected": expect, "what": what}
        try:
            made = make(ref)
            patch = made if made.lstrip().startswith("diff --git") else patch_from_edit(spec["image_name"], made)
            res = ev.evaluate(iid, patch, OUT / iid / name, ROOT / "hidden", workers=4)
            row.update(category=res["category"], resolved=res["resolved"], f2p=f"{res['f2p_passed']}/{res['f2p_total']}",
                       p2p_not_passed=res["p2p_not_passed"], unexpected_failures=res.get("unexpected_failures"),
                       failing_targets={k: v for k, v in res.get("f2p_status", {}).items() if v != "passed"},
                       identical_to_reference=sorted(l for l in patch.splitlines() if l[:1] in "+-" and not l.startswith(("+++", "---")))
                       == sorted(l for l in ref.splitlines() if l[:1] in "+-" and not l.startswith(("+++", "---"))))
            row["verdict"] = "accepted" if res["resolved"] else "rejected"
            # a rejection only counts as coverage evidence if it comes from a target assertion, not from breakage
            row["ok"] = row["verdict"] == expect and (expect == "accepted" or (bool(row["failing_targets"]) and res["category"] == "functional_fail"))
        except Exception as e:  # recorded as unverified, never as evidence
            row.update(verdict="unverified", ok=None, error=f"{type(e).__name__}: {str(e)[:300]}")
        rows.append(row)
        print(json.dumps({k: row.get(k) for k in ("instance_id", "case", "expected", "verdict", "category", "f2p", "p2p_not_passed", "ok", "error")}), flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "coverage_audit.json").write_text(json.dumps(rows, indent=1))


if __name__ == "__main__":
    main()
