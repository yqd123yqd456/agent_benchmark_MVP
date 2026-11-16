#!/usr/bin/env python3
"""Aggregate the evidence of GitHub Actions task jobs into one summary (JSON + Markdown).

Input: a directory into which the job artifacts were extracted (each artifact contains
runs/<run>/<key>/<tag>/..., results/<run>/<key>/<tag>/..., logs/actions/<run>/<key>/<tag>/...).
Several dispatches (tags) of the same run can be extracted into the same directory; for each
task x model the last tag that has evidence is the final result and all tags are listed.

A job that left no evidence, an infrastructure error and a budget stop are NOT model failures;
they are listed separately and named in the retry list.

Usage: python scripts/actions_aggregate.py --root agg --run-id <run> --manifest tasks/rounds/r3_hl10_actions.json \
           --out agg/summary/<run>
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "eval"))
import actions_plan  # noqa: E402
import evaluate as ev  # noqa: E402


def read_json(p: Path):
    try:
        return json.loads(p.read_text())
    except (OSError, json.JSONDecodeError):
        return None


def traj_stats(traj: dict | None) -> dict:
    """Token usage and first/last model-response time of one trajectory."""
    s = {"prompt_tokens": 0, "completion_tokens": 0, "cached_tokens": 0, "t_first": None, "t_last": None}
    for m in (traj or {}).get("messages", []):
        e = m.get("extra") if isinstance(m.get("extra"), dict) else {}
        if "timestamp" in e:
            s["t_first"] = min(s["t_first"] or e["timestamp"], e["timestamp"])
            s["t_last"] = max(s["t_last"] or e["timestamp"], e["timestamp"])
        u = (e.get("response") or {}).get("usage") if isinstance(e.get("response"), dict) else None
        if u:
            s["prompt_tokens"] += u.get("prompt_tokens") or 0
            s["completion_tokens"] += u.get("completion_tokens") or 0
            s["cached_tokens"] += ((u.get("prompt_tokens_details") or {}).get("cached_tokens") or 0)
    return s


def one_dispatch(root: Path, run_id: str, job: dict, tag: str) -> dict:
    key, iid, cond = job["key"], job["instance_id"], job["condition"]
    run_dir = root / "runs" / run_id / key / tag
    res_dir = root / "results" / run_id / key / tag
    log_dir = root / "logs" / "actions" / run_id / key / tag
    meta = read_json(log_dir / "job_meta.json") or {}
    machine = read_json(log_dir / "machine.json") or {}
    row = {"key": key, "instance_id": iid, "condition": cond, "model": job["model"], "kind": job["kind"], "tag": tag,
           "exit_reason": meta.get("exit_reason"), "category": None, "resolved": None, "f2p": None,
           "p2p_not_passed": None, "attempts": 0, "exit_status": None, "api_calls": None, "cost_usd": None,
           "access_check_usd": None, "prompt_tokens": None, "completion_tokens": None, "cached_tokens": None,
           "prep_seconds": (meta.get("phases", {}).get("prepare") or {}).get("seconds"),
           "reference_check_seconds": (meta.get("phases", {}).get("reference") or {}).get("seconds"),
           "agent_seconds": None, "eval_seconds": None, "job_start": (meta.get("phases", {}).get("prepare") or {}).get("start"),
           "job_end": meta.get("finalized_at"), "agent_interval": None, "runner_cpus": machine.get("cpus"),
           "runner_mem_gb": round(machine["mem_total_kb"] / 1048576, 1) if machine.get("mem_total_kb") else None,
           "eval_limits": machine.get("eval_limits"), "task_image_id": machine.get("task_image_id"),
           "image_pip_freeze_sha256": machine.get("image_pip_freeze_sha256"),
           "github_run_id": (meta.get("github") or {}).get("GITHUB_RUN_ID"),
           "evidence_possibly_incomplete": meta.get("evidence_possibly_incomplete"), "infra_error": None}
    score = None
    if job["kind"] == "grade_only":
        score = read_json(res_dir / "grade_only" / iid / "score.json")
        row["attempts"] = 1 if score else 0
    else:
        summary = read_json(run_dir / "summary.json")
        attempts = sorted((run_dir / cond).glob("attempt*"), key=lambda p: int(p.name[7:])) if (run_dir / cond).exists() else []
        row["attempts"] = len(attempts)
        if summary:
            row["cost_usd"] = summary["spent_usd"].get(cond)          # all attempts + access check
            row["access_check_usd"] = summary.get("access_check_usd", {}).get(cond)
        tok = {"prompt_tokens": 0, "completion_tokens": 0, "cached_tokens": 0}
        for a in attempts:
            d = a / iid
            traj = read_json(d / f"{iid}.traj.json") or read_json(d / f"{iid}.live.traj.json")
            st = traj_stats(traj)
            for k in tok:
                tok[k] += st[k]
            if a == attempts[-1]:
                info = (traj or {}).get("info", {})
                row["exit_status"] = info.get("exit_status")
                row["api_calls"] = info.get("model_stats", {}).get("api_calls")
                started = read_json(d / "started.json")
                if started and st["t_last"]:
                    row["agent_interval"] = [started["agent_started_at"], st["t_last"]]
                    row["agent_seconds"] = round(st["t_last"] - started["agent_started_at"], 1)
                score = read_json(res_dir / cond / a.name / iid / "score.json")
        if attempts:
            row.update(tok)
    if score:
        row.update(category=score.get("category"), resolved=bool(score.get("resolved")),
                   p2p_not_passed=score.get("p2p_not_passed"), eval_seconds=score.get("duration_s"),
                   infra_error=(score.get("infra_error") or None))
        if "f2p_total" in score:
            row["f2p"] = f"{score.get('f2p_passed')}/{score.get('f2p_total')}"
    # outcome class: exactly one of resolved / model_failure / budget_exceeded / infra_error / missing
    if not meta and not score:
        row["outcome"] = "missing"
    elif score and score.get("category") == ev.RESOLVED:
        row["outcome"] = "resolved"
    elif score and score.get("category") in ev.MODEL_FAILURES:
        row["outcome"] = "model_failure"
    elif score and score.get("category") == "budget_exceeded":
        row["outcome"] = "budget_exceeded"
    else:
        row["outcome"] = "infra_error"
    return row


def peak(intervals: list[list[float]]) -> int:
    events = sorted([(a, 1) for a, b in intervals] + [(b, -1) for a, b in intervals], key=lambda e: (e[0], e[1]))
    cur = best = 0
    for _, d in events:
        cur += d
        best = max(best, cur)
    return best


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, required=True)
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--manifest", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--only", default="", help="restrict the expected jobs (same meaning as in actions_plan.py)")
    args = ap.parse_args()
    manifest = json.loads((ROOT / args.manifest).read_text())
    jobs = actions_plan.build(manifest, {k.strip() for k in args.only.split(",") if k.strip()})

    final, all_rows = [], []
    for job in jobs:
        tags = sorted({p.name for base in ("runs", "results", "logs/actions")
                       for p in (args.root / base / args.run_id / job["key"]).glob("*") if p.is_dir()})
        rows = [one_dispatch(args.root, args.run_id, job, t) for t in tags]
        all_rows += rows
        final.append(rows[-1] if rows else {**one_dispatch(args.root, args.run_id, job, "-"), "tag": None})

    iso = lambda t: datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if t else None  # noqa: E731
    job_iv = [[r["job_start"], r["job_end"]] for r in all_rows if r["job_start"] and r["job_end"]]
    agent_iv = [r["agent_interval"] for r in all_rows if r["agent_interval"]]
    per_model = {}
    for cond, model in manifest["conditions"].items():
        fr = [r for r in final if r["condition"] == cond]
        ar = [r for r in all_rows if r["condition"] == cond]
        n_valid = sum(r["outcome"] in ("resolved", "model_failure") for r in fr)
        per_model[cond] = {
            "model": model, "expected": len(fr), "resolved": sum(r["outcome"] == "resolved" for r in fr),
            "model_failure": sum(r["outcome"] == "model_failure" for r in fr),
            "budget_exceeded": sum(r["outcome"] == "budget_exceeded" for r in fr),
            "infra_error": sum(r["outcome"] == "infra_error" for r in fr),
            "missing": sum(r["outcome"] == "missing" for r in fr), "valid_results": n_valid,
            "api_cost_usd_estimate_all_dispatches": round(sum(r["cost_usd"] or 0 for r in ar), 6),
            "prompt_tokens": sum(r["prompt_tokens"] or 0 for r in ar),
            "completion_tokens": sum(r["completion_tokens"] or 0 for r in ar),
            "api_calls_final": sum(r["api_calls"] or 0 for r in fr),
            "agent_seconds_final": round(sum(r["agent_seconds"] or 0 for r in fr), 1),
            "eval_seconds_final": round(sum(r["eval_seconds"] or 0 for r in fr), 1)}
    summary = {
        "run_id": args.run_id, "generated": iso(datetime.now(timezone.utc).timestamp()),
        "manifest": str(args.manifest), "expected_jobs": len(jobs),
        "complete": all(r["outcome"] in ("resolved", "model_failure") for r in final),
        "needs_retry": [r["key"] for r in final if r["outcome"] in ("infra_error", "missing")],
        "budget_exceeded": [r["key"] for r in final if r["outcome"] == "budget_exceeded"],
        "missing": [r["key"] for r in final if r["outcome"] == "missing"],
        "measured": {
            "max_overlapping_jobs": peak(job_iv), "max_overlapping_agents": peak(agent_iv),
            "first_job_start": iso(min((a for a, _ in job_iv), default=None)),
            "last_job_end": iso(max((b for _, b in job_iv), default=None)),
            "wall_seconds_first_start_to_last_end": round(max(b for _, b in job_iv) - min(a for a, _ in job_iv)) if job_iv else None,
            "runner_seconds_sum": round(sum(b - a for a, b in job_iv)),
            "note": "Job overlap is measured from each job's first benchmark step to its finalize step; "
                    "runner start-up and queueing before that are not included. Billing rounds every job up to a minute."},
        "api_cost_usd_estimate": round(sum(r["cost_usd"] or 0 for r in all_rows), 6),
        "api_cost_note": "Estimate from litellm's price table and reported token usage (includes access checks and "
                         "every attempt). It is not a provider invoice.",
        "sum_of_job_budgets_usd": round(sum(j["budget"] for j in jobs if j["kind"] == "agent"), 2),
        "runner_resources": sorted({(r["runner_cpus"], r["runner_mem_gb"]) for r in all_rows if r["runner_cpus"]}),
        "distinct_image_dependency_sets": len({r["image_pip_freeze_sha256"] for r in all_rows if r["image_pip_freeze_sha256"]}),
        "per_model": per_model, "final_rows": final, "all_dispatch_rows": all_rows,
    }
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "summary.json").write_text(json.dumps(summary, indent=1))

    cols = ["instance_id", "condition", "outcome", "category", "f2p", "p2p_not_passed", "exit_status", "attempts",
            "api_calls", "cost_usd", "prompt_tokens", "completion_tokens", "prep_seconds", "agent_seconds",
            "eval_seconds", "tag", "exit_reason"]
    m = summary["measured"]
    md = [f"# GitHub Actions round {args.run_id}", "",
          f"Generated {summary['generated']}. Expected jobs: {len(jobs)}. "
          f"All have a valid result: **{'yes' if summary['complete'] else 'no'}**.", "",
          "## Per task and model (final dispatch)", "", "| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for r in final:
        md.append("| " + " | ".join("" if r.get(c) is None else str(r[c]) for c in cols) + " |")
    md += ["", "## Per model", "",
           "| condition | model | expected | resolved | model failure | budget stop | infra error | missing | API cost est. USD | prompt tok | completion tok |",
           "|---|---|---|---|---|---|---|---|---|---|---|"]
    for cond, s in per_model.items():
        md.append(f"| {cond} | {s['model']} | {s['expected']} | {s['resolved']} | {s['model_failure']} | {s['budget_exceeded']} | "
                  f"{s['infra_error']} | {s['missing']} | {s['api_cost_usd_estimate_all_dispatches']} | {s['prompt_tokens']} | {s['completion_tokens']} |")
    md += ["", "Infrastructure errors, budget stops and missing jobs are not model failures and are not counted as unresolved.", "",
           "## Needs retry / missing", "",
           f"- Needs retry (infrastructure error or no evidence): {summary['needs_retry'] or 'none'}",
           f"- Missing evidence: {summary['missing'] or 'none'}",
           f"- Stopped by budget (not retried automatically): {summary['budget_exceeded'] or 'none'}", "",
           "## Measured", "",
           f"- Max overlapping jobs: {m['max_overlapping_jobs']}; max overlapping agents: {m['max_overlapping_agents']}",
           f"- First job start {m['first_job_start']}, last job end {m['last_job_end']}, wall {m['wall_seconds_first_start_to_last_end']} s",
           f"- Sum of job durations: {m['runner_seconds_sum']} s ({m['note']})",
           f"- API cost estimate: ${summary['api_cost_usd_estimate']} of ${summary['sum_of_job_budgets_usd']} total job budgets. {summary['api_cost_note']}",
           f"- Runner (CPUs, GiB RAM): {summary['runner_resources']}; distinct task-image dependency sets: {summary['distinct_image_dependency_sets']}", ""]
    if len(all_rows) > len(final):
        md += ["## All dispatches", "", "| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
        for r in all_rows:
            md.append("| " + " | ".join("" if r.get(c) is None else str(r[c]) for c in cols) + " |")
    (args.out / "summary.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
