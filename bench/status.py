#!/usr/bin/env python3
"""Print the live status table of a round.

Usage: python bench/status.py [run-id] [--json]     (default run-id: logs/rounds/LATEST)
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    ids = [a for a in sys.argv[1:] if not a.startswith("--")]
    run_id = ids[0] if ids else (ROOT / "logs" / "rounds" / "LATEST").read_text().strip()
    run = ROOT / "runs" / run_id
    st = json.loads((run / "status.json").read_text())
    if "--json" in sys.argv:
        print(json.dumps(st, indent=1))
        return
    print(f"run {st['run_id']}  updated {st['updated']}  elapsed {st['elapsed_s']}s  "
          f"spent {st['spent_usd']} / budget {st['budget_per_provider_usd']} per provider"
          f"{'  [DONE]' if (run / 'DONE').exists() else ''}")
    cols = ["condition", "instance_id", "attempt", "phase", "agent_start_utc", "agent_seconds", "last_update_utc",
            "api_calls", "cost_usd", "exit_status", "submitted_patch", "category", "f2p", "p2p_not_passed"]
    rows = [[("" if r[c] is None else str(r[c])) for c in cols] for r in st["rows"]]
    widths = [max(len(c), *(len(r[i]) for r in rows)) if rows else len(c) for i, c in enumerate(cols)]
    print("  ".join(c.ljust(w) for c, w in zip(cols, widths)))
    for r in rows:
        print("  ".join(v.ljust(w) for v, w in zip(r, widths)))


if __name__ == "__main__":
    main()
