#!/usr/bin/env python3
"""Collect every recorded agent run into one machine-readable table.

Reads the raw outputs committed under runs/ and results/ (both layouts: local rounds and
GitHub Actions shards) and writes submission/results/all_records.csv, one row per
task x condition x run x attempt. Nothing is typed in by hand: every value comes from a
summary.json / score.json / test_results.json written by the harness or the grader.

Records graded by an older grader are re-graded offline with the current grade() function
from the stored per-test results (no Docker, no API). The original values are kept in the
`orig_*` columns. Re-grading is only marked valid when the task's hidden tests have not
changed since the run (checked with git history when available).

Usage: python submission/scripts/collect_records.py
"""
from __future__ import annotations

import csv
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "eval"))
import evaluate as ev  # noqa: E402  (the benchmark grader; only its pure grade() is used)

OUT = ROOT / "submission" / "results" / "all_records.csv"
COST_LIMIT_PER_TASK = 1.0  # bench/configs/sqlglot.yaml agent.cost_limit

FIELDS = [
    "instance_id", "condition", "model", "run_id", "layout", "attempt", "run_started_utc", "run_state",
    "runtime_protocol", "step_limit", "wall_time", "exit_status", "stop_reason", "status",
    "category", "resolved", "score", "f2p_passed", "f2p_total", "p2p_not_passed", "unexpected_failures",
    "grader_version", "task_version", "orig_grader_version", "orig_category", "orig_resolved", "orig_score",
    "regrade", "api_calls", "cost_usd", "agent_seconds", "model_query_seconds", "tool_seconds", "eval_seconds",
    "patch_bytes", "code_sha", "github_run_id", "score_file", "trajectory_file",
]


def rel(p: Path) -> str:
    return p.relative_to(ROOT).as_posix()


def iso(ts: float | None) -> str:
    return datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if ts else ""


def run_id_time(run_id: str) -> float | None:
    m = re.search(r"(\d{8})_(\d{6})", run_id)
    if not m:
        return None
    return datetime.strptime(m.group(1) + m.group(2), "%Y%m%d%H%M%S").replace(tzinfo=timezone.utc).timestamp()


_git_cache: dict[str, float | None] = {}


def last_change(path: str) -> float | None:
    """Commit time of the last change of a tracked file, None when git is not available."""
    if path not in _git_cache:
        try:
            out = subprocess.run(["git", "log", "-1", "--format=%ct", "--", path], cwd=ROOT,
                                 capture_output=True, text=True, timeout=30).stdout.strip()
            _git_cache[path] = float(out) if out else None
        except Exception:
            _git_cache[path] = None
    return _git_cache[path]


def stop_reason(exit_status: str | None, api_calls, agent_seconds, cost, step_limit, wall_time) -> str:
    if exit_status == "Submitted":
        return "submitted"
    if exit_status == "RepeatedFormatError":
        return "format_error"
    if exit_status == "LimitsExceeded":
        if step_limit and api_calls is not None and api_calls >= step_limit:
            return "step_limit"
        if wall_time and agent_seconds is not None and agent_seconds >= wall_time:
            return "wall_time_limit"
        if cost is not None and cost >= COST_LIMIT_PER_TASK:
            return "cost_limit"
        return "limit_unknown"
    return (exit_status or "none").lower()


def regrade(row: dict, score: dict, score_path: Path, run_time: float | None) -> None:
    """Fill grader columns; re-grade with the current grader when the stored one is older."""
    row.update(orig_grader_version=score.get("eval_version"), orig_category=score.get("category"),
               orig_resolved=score.get("resolved"), orig_score=score.get("score"))
    final, how = score, "not_needed"
    if score.get("eval_version") != ev.EVAL_VERSION:
        tests_file = score_path.with_name("test_results.json")
        spec_file = ROOT / "hidden" / row["instance_id"] / "spec.json"
        if not spec_file.exists():
            how = "impossible_task_material_missing"
        elif not tests_file.exists():
            # No test run happened (empty or invalid patch, infra error): the category does not depend on the grader.
            how = "not_needed_no_test_run"
        else:
            spec = json.loads(spec_file.read_text())
            known = list(spec.get("known_failures") or (spec.get("reference_not_passing", []) + spec.get("flaky_excluded", [])))
            rec = {k: score.get(k) for k in ("image", "stage", "apply_mode", "changed_files", "pytest_exit_code",
                                             "timed_out", "duration_s", "infra_error", "resources")}
            rec["tests"] = json.loads(tests_file.read_text())
            rec["reverted_files"] = score.get("patch_files_reverted")
            final = ev.grade(rec, spec["FAIL_TO_PASS"], spec["PASS_TO_PASS"], {})
            final["task_version"] = spec.get("task_version", 1)
            changed = last_change(f"hidden/{row['instance_id']}/tests.tar")
            if changed is None or run_time is None:
                how = "offline_unverified_test_history"
            elif changed > run_time:
                how = "offline_invalid_tests_changed_after_run"
            else:
                how = "offline_ok"
    # Without a test run the category (empty/invalid patch) is the same under every grader version.
    version = ev.EVAL_VERSION if how == "not_needed_no_test_run" else final.get("eval_version")
    row.update(regrade=how, grader_version=version, category=final.get("category"),
               resolved=final.get("resolved"), score=final.get("score"), f2p_passed=final.get("f2p_passed"),
               f2p_total=final.get("f2p_total"), p2p_not_passed=final.get("p2p_not_passed"),
               unexpected_failures=final.get("unexpected_failures"),
               task_version=final.get("task_version", score.get("task_version", 1)),
               patch_bytes=score.get("patch_bytes"))
    cat = row["category"]
    row["status"] = ("resolved" if row["resolved"] else "infra_error" if cat in (None, "infra_error")
                     else "model_failure")


def base_row(r: dict, run_id: str, layout: str, settings: dict, started: float | None, state: str) -> dict:
    row = dict.fromkeys(FIELDS, "")
    row.update(instance_id=r["instance_id"], condition=r["condition"], model=r.get("model"), run_id=run_id,
               layout=layout, attempt=r.get("attempt", 1), run_started_utc=iso(started), run_state=state,
               runtime_protocol=r.get("runtime_protocol", ""), step_limit=settings.get("step_limit"),
               wall_time=settings.get("wall_time"), exit_status=r.get("exit_status"),
               api_calls=r.get("api_calls"), cost_usd=r.get("cost_usd"), agent_seconds=r.get("agent_seconds"),
               model_query_seconds=r.get("model_query_seconds"), tool_seconds=r.get("tool_seconds"),
               eval_seconds=r.get("eval_seconds"))
    row["stop_reason"] = stop_reason(r.get("exit_status"), r.get("api_calls"), r.get("agent_seconds"),
                                     r.get("cost_usd"), settings.get("step_limit"), settings.get("wall_time"))
    return row


def attach(row: dict, res_dir: Path, run_dir: Path, started: float | None) -> None:
    iid = row["instance_id"]
    score_path = res_dir / iid / "score.json"
    traj = run_dir / iid / f"{iid}.traj.json"
    row["trajectory_file"] = rel(traj) if traj.exists() else ""
    if score_path.exists():
        row["score_file"] = rel(score_path)
        regrade(row, json.loads(score_path.read_text()), score_path, started)
    else:
        row.update(status="infra_error", category="no_score_file", resolved=False, score="", regrade="no_score")


def collect() -> list[dict]:
    rows: list[dict] = []
    for summary_path in sorted((ROOT / "runs").rglob("summary.json")):
        d = json.loads(summary_path.read_text())
        if "all_attempt_rows" not in d:
            continue
        run_dir = summary_path.parent
        run_id = run_dir.relative_to(ROOT / "runs").as_posix()
        top = run_id.split("/")[0]
        layout = "actions_shard" if "/" in run_id else "local_round"
        settings = d.get("settings", {})
        gha = {}
        if layout == "actions_shard":
            agg = ROOT / "results" / top / "_summary" / "summary.json"
            if agg.exists():
                a = json.loads(agg.read_text())
                gha = {r["key"] + "/" + r["tag"]: r for r in a.get("all_dispatch_rows", []) if r.get("tag")}
                gha["_start"] = min((s["started"] for s in a.get("shards", [])), default=None)
        started = gha.get("_start") or run_id_time(top)
        state = "aborted" if (run_dir / "ABORTED").exists() else "completed" if (run_dir / "DONE").exists() else "unknown"
        for r in d["all_attempt_rows"]:
            if (r.get("model") or "") == "scripted":
                continue  # pipeline tests with a scripted agent are not model results
            row = base_row(r, run_id, layout, settings, started, state)
            sub = Path(r["condition"]) / f"attempt{r.get('attempt', 1)}"
            attach(row, ROOT / "results" / run_id / sub, run_dir / sub, started)
            g = gha.get(run_id.split("/", 1)[1]) if layout == "actions_shard" else None
            if g:
                row.update(code_sha=g.get("code_sha"), github_run_id=g.get("github_run_id"))
                if g.get("outcome") == "budget_exceeded":
                    row["stop_reason"] = "budget_stop"
            rows.append(row)
    # Aborted local rounds have no summary.json; their graded attempts are still listed (never used as results).
    for marker in sorted((ROOT / "runs").rglob("ABORTED")):
        run_dir = marker.parent
        run_id = run_dir.relative_to(ROOT / "runs").as_posix()
        args = json.loads((run_dir / "round_args.json").read_text()) if (run_dir / "round_args.json").exists() else {}
        models = dict(c.split("=", 1) for c in args.get("condition", []))
        for score_path in sorted((ROOT / "results" / run_id).rglob("score.json")):
            cond, attempt = score_path.parts[-4], score_path.parts[-3]
            r = {"instance_id": score_path.parent.name, "condition": cond, "model": models.get(cond),
                 "attempt": int(attempt.replace("attempt", "") or 1)}
            row = base_row(r, run_id, "local_round", args, run_id_time(run_id), "aborted")
            row["stop_reason"] = "run_aborted_by_operator"
            attach(row, score_path.parents[1], run_dir / cond / attempt, run_id_time(run_id))
            rows.append(row)
    rows.sort(key=lambda r: (r["instance_id"], r["condition"], r["run_started_utc"], r["run_id"], int(r["attempt"])))
    return rows


def main() -> None:
    rows = collect()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    flips = [r for r in rows if r["regrade"].startswith("offline") and r["orig_category"] != r["category"]]
    print(f"{len(rows)} records -> {rel(OUT)}; grader {ev.EVAL_VERSION}; "
          f"{sum(r['regrade'].startswith('offline') for r in rows)} re-graded offline, {len(flips)} changed category")
    for r in flips:
        print(f"  changed: {r['instance_id']} {r['condition']} {r['run_id']}: {r['orig_category']} -> {r['category']}")


if __name__ == "__main__":
    main()
