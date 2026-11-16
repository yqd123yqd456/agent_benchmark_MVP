#!/usr/bin/env python3
"""Compare one condition of two rounds task by task (agent phases, commands, grading).

Usage:
  python scripts/round3_report.py --old r2_codespace_20261115_222042 --new <run-id> --condition haiku
  python scripts/round3_report.py --new <run-id> --condition haiku --out docs/round3_haiku_runtime_v2.md

Sources per task (final attempt of the condition):
  runs/<run>/<cond>/attemptN/<id>/<id>.traj.json   calls, cost, commands, exit status
  runs/<run>/<cond>/attemptN/<id>/timing.jsonl     runtime v2 only: measured model/tool seconds
  results/<run>/<cond>/attemptN/<id>/score.json    category, F2P/P2P, grading duration, resources
  logs/rounds/<run>/orchestrator.log               time of the "graded" line (1 s resolution)

Runs without timing.jsonl (runtime v1) get phase times ESTIMATED from trajectory timestamps:
tool time = tool-result timestamp minus the preceding assistant timestamp, the rest of the agent
interval is "model + overhead". The two methods are not the same measurement; the table says which
one was used. Nothing is invented: a value that cannot be derived is printed as "n/a".
"""
from __future__ import annotations

import argparse
import calendar
import json
import re
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# `pytest tests` / `pytest tests/` with no narrower path: the whole suite.
FULL_SUITE = re.compile(r"pytest(?:\s+-\S+(?:\s+(?!tests)\S+)?)*\s+tests/?(?=\s|$|;|\||&|\))")
SLEEP = re.compile(r"\bsleep\s+(\d+(?:\.\d+)?)")
BACKGROUND = re.compile(r"&\s*\)|&\s*$|&\s*;|\bnohup\b|&\s*\n")


def read_json(p: Path):
    try:
        return json.loads(p.read_text())
    except (OSError, ValueError):
        return None


def last_attempt(base: Path, iid: str) -> Path | None:
    hits = sorted((d for d in base.glob("attempt*") if (d / iid).is_dir()), key=lambda d: int(d.name[7:]))
    return hits[-1] if hits else None


def graded_at(run_id: str, cond: str, iid: str) -> float | None:
    log = ROOT / "logs" / "rounds" / run_id / "orchestrator.log"
    if not log.exists():
        return None
    stamp = None
    for line in log.read_text(errors="replace").splitlines():
        m = re.match(r"\[(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\] graded (\S+) attempt\d+ (\S+):", line)
        if m and m.group(2) == cond and m.group(3) == iid:
            stamp = calendar.timegm(time.strptime(m.group(1), "%Y-%m-%dT%H:%M:%SZ"))
    return stamp


def task_row(run_id: str, cond: str, iid: str) -> dict:
    row: dict = {"run_id": run_id, "instance_id": iid, "found": False}
    att = last_attempt(ROOT / "runs" / run_id / cond, iid)
    if att is None:
        return row
    traj = read_json(att / iid / f"{iid}.traj.json")
    if traj is None:
        return row
    info = traj.get("info", {})
    row.update(found=True, attempt=att.name, exit_status=info.get("exit_status"),
               api_calls=info.get("model_stats", {}).get("api_calls"),
               cost_usd=info.get("model_stats", {}).get("instance_cost"),
               runtime_protocol=info.get("runtime_protocol") or "v1 (no timing file)",
               submitted_patch=bool((info.get("submission") or "").strip()))

    # --- commands and trajectory-interval estimates -------------------------------------
    stamps, cmds, est_tool, traj_timeouts = [], [], 0.0, 0
    prev_assistant = None
    for m in traj.get("messages", []):
        e = m.get("extra") if isinstance(m.get("extra"), dict) else {}
        ts = e.get("timestamp")
        if ts is not None:
            stamps.append(ts)
        if m.get("role") == "assistant":
            prev_assistant = ts
            cmds += [a.get("command", "") for a in e.get("actions", [])]
        elif m.get("role") == "tool":
            if ts is not None and prev_assistant is not None:
                est_tool += max(0.0, ts - prev_assistant)
            if e.get("exception_type") == "TimeoutExpired" or e.get("returncode") == 124:
                traj_timeouts += 1
    started = (read_json(att / iid / "started.json") or {}).get("agent_started_at")
    if started and stamps:  # same definition as bench/round.py: agent start marker to last message
        agent_s = max(stamps) - started
    else:
        agent_s = max(stamps) - min(stamps) if len(stamps) >= 2 else None
    row["agent_seconds"] = agent_s
    row["agent_end"] = max(stamps) if stamps else None
    row["full_suite_commands"] = sum(bool(FULL_SUITE.search(c)) for c in cmds)
    sleeps = [float(s) for c in cmds for s in SLEEP.findall(c)]
    row["sleep_commands"] = len(sleeps)
    row["sleep_seconds_requested"] = sum(sleeps)
    row["sleeps"] = sleeps
    row["background_commands"] = sum(bool(BACKGROUND.search(c)) for c in cmds)
    row["n_commands"] = len(cmds)

    # --- measured phases (runtime v2) or estimates (v1) ---------------------------------
    timing_file = att / iid / "timing.jsonl"
    if timing_file.exists():
        events = [json.loads(l) for l in timing_file.read_text().splitlines() if l.strip()]
        tool = [e for e in events if e["phase"] == "tool"]
        row.update(phase_method="measured (timing.jsonl)",
                   model_seconds=sum(e["duration_s"] for e in events if e["phase"] == "model_query"),
                   tool_seconds=sum(e["duration_s"] for e in tool),
                   command_timeouts=sum(e.get("returncode") == 124 for e in tool),
                   tool_errors=sum(e.get("outcome") not in ("returned", "Submitted") for e in tool),
                   model_query_errors=sum(e.get("outcome") != "returned" for e in events
                                          if e["phase"] == "model_query"),
                   longest_tool_seconds=max((e["duration_s"] for e in tool), default=0.0))
    else:
        row.update(phase_method="estimated (trajectory timestamps)", tool_seconds=est_tool,
                   model_seconds=(agent_s - est_tool) if agent_s is not None else None,
                   command_timeouts=traj_timeouts, tool_errors=None, model_query_errors=None,
                   longest_tool_seconds=None)

    # --- grading --------------------------------------------------------------------------
    res = last_attempt(ROOT / "results" / run_id / cond, iid)
    score = read_json(res / iid / "score.json") if res else None
    if score:
        row.update(category=score.get("category"), resolved=score.get("resolved"),
                   f2p=f"{score.get('f2p_passed')}/{score.get('f2p_total')}",
                   p2p_not_passed=score.get("p2p_not_passed"), eval_seconds=score.get("duration_s"),
                   eval_version=score.get("eval_version"), eval_resources=score.get("resources"),
                   patch_files_dropped=score.get("patch_files_dropped"),
                   patch_files_reverted=score.get("patch_files_reverted"))
    g = graded_at(run_id, cond, iid)
    if g and row.get("eval_seconds") is not None and row.get("agent_end"):
        # "graded" is logged when the coordinator notices completion (poll interval, 1 s stamps).
        row["grade_wait_seconds_approx"] = max(0.0, g - row["eval_seconds"] - row["agent_end"])
        row["submit_to_graded_seconds_approx"] = g - row["agent_end"]
    return row


def fmt(v, nd=1):
    if v is None:
        return "n/a"
    if isinstance(v, bool):
        return "yes" if v else "no"
    if isinstance(v, float):
        return f"{v:.{nd}f}"
    return str(v)


ROWS = [
    ("runtime protocol", "runtime_protocol"), ("phase timing method", "phase_method"),
    ("agent seconds (start marker to last message)", "agent_seconds"),
    ("model query seconds", "model_seconds"), ("tool seconds", "tool_seconds"),
    ("longest single command (s)", "longest_tool_seconds"),
    ("API calls", "api_calls"), ("cost USD", "cost_usd"),
    ("model query errors (exceptions)", "model_query_errors"),
    ("commands issued", "n_commands"), ("whole-suite pytest commands", "full_suite_commands"),
    ("commands containing sleep", "sleep_commands"), ("sleep seconds requested", "sleep_seconds_requested"),
    ("commands starting background jobs", "background_commands"),
    ("command timeouts", "command_timeouts"), ("tool errors other than timeout", "tool_errors"),
    ("exit status", "exit_status"), ("patch submitted", "submitted_patch"),
    ("category", "category"), ("resolved", "resolved"), ("F2P passed", "f2p"),
    ("P2P not passed", "p2p_not_passed"), ("grader version", "eval_version"),
    ("grading resources", "eval_resources"), ("grading seconds (container)", "eval_seconds"),
    ("wait before grading started (s, approx.)", "grade_wait_seconds_approx"),
    ("submission to graded (s, approx.)", "submit_to_graded_seconds_approx"),
]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--new", required=True)
    ap.add_argument("--old")
    ap.add_argument("--condition", default="haiku")
    ap.add_argument("--instances", nargs="*")
    ap.add_argument("--out", type=Path, help="also write the Markdown tables to this file")
    args = ap.parse_args()

    args_file = read_json(ROOT / "runs" / args.new / "round_args.json") or {}
    ids = args.instances or args_file.get("instances") or []
    if not ids:
        raise SystemExit("no instances: pass --instances or make sure runs/<new>/round_args.json exists")
    runs = [r for r in (args.old, args.new) if r]
    lines, data = [], {}
    for iid in ids:
        rows = [task_row(r, args.condition, iid) for r in runs]
        data[iid] = rows
        lines += [f"### {iid} ({args.condition})", "", "| item | " + " | ".join(runs) + " |",
                  "|---|" + "---|" * len(runs)]
        for label, key in ROWS:
            nd = 6 if key == "cost_usd" else 1
            lines.append(f"| {label} | " + " | ".join(fmt(r.get(key), nd) if r["found"] else "missing"
                                                      for r in rows) + " |")
        if len(rows) == 2 and all(r["found"] for r in rows):
            for label, key in (("agent", "agent_seconds"), ("tool", "tool_seconds"), ("model", "model_seconds"),
                               ("grading", "eval_seconds")):
                a, b = rows[0].get(key), rows[1].get(key)
                if a is not None and b is not None:
                    lines.append(f"| change in {label} seconds (new - old) | {b - a:+.1f} | |")
        lines.append("")
    text = "\n".join(lines)
    print(text)
    out_json = ROOT / "runs" / args.new / f"comparison_{args.condition}.json"
    if out_json.parent.is_dir():
        out_json.write_text(json.dumps(data, indent=1))
    if args.out:
        args.out.write_text(text + "\n")


if __name__ == "__main__":
    main()
