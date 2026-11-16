#!/usr/bin/env python3
"""Aggregate the evidence of sharded GitHub Actions runs into one summary (JSON + Markdown).

Input: a directory into which the artifacts were merged (scripts/actions_shard.py merge); it may
hold several dispatches (tags) of the same run. The expected set is recomputed from the manifest:
every task x model must appear exactly once in the assignment.

For each expected combination the final record is the first dispatch with a valid model score
(or a budget stop); otherwise the latest dispatch. A missing record, an infrastructure error and a
budget stop are NOT model failures and are reported separately.

Exit code: 0 only if every expected combination has a record and none needs a rerun
(and, for manifests with "expect", every expectation holds). A green workflow is not that check.

Usage: python scripts/actions_aggregate.py --root agg --run-id <run> --manifest tasks/rounds/dev20_actions.json --out <dir>
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import actions_shard as sh  # noqa: E402


def traj_stats(traj: dict | None) -> dict:
    s = {"prompt_tokens": 0, "completion_tokens": 0, "cached_tokens": 0, "t_last": None}
    for m in (traj or {}).get("messages", []):
        e = m.get("extra") if isinstance(m.get("extra"), dict) else {}
        if "timestamp" in e:
            s["t_last"] = max(s["t_last"] or e["timestamp"], e["timestamp"])
        u = (e.get("response") or {}).get("usage") if isinstance(e.get("response"), dict) else None
        if u:
            s["prompt_tokens"] += u.get("prompt_tokens") or 0
            s["completion_tokens"] += u.get("completion_tokens") or 0
            s["cached_tokens"] += ((u.get("prompt_tokens_details") or {}).get("cached_tokens") or 0)
    return s


def agent_fields(root: Path, run_id: str, slot: dict, d: dict) -> dict:
    """Agent-side numbers of one agent dispatch (all attempts for cost/tokens, last attempt for the rest)."""
    key, iid, cond = slot["key"], slot["instance_id"], slot["condition"]
    run_dir = root / "runs" / run_id / key / d["tag"]
    out = {"attempts": d["attempts"], "exit_status": d["exit_status"], "api_calls": None, "cost_usd": None,
           "access_check_usd": None, "prompt_tokens": 0, "completion_tokens": 0, "cached_tokens": 0,
           "agent_seconds": None, "model_query_seconds": None, "tool_seconds": None, "command_timeouts": None,
           "agent_interval": None}
    summ = d["summary"]
    if summ:
        out["cost_usd"] = summ["spent_usd"].get(cond)
        out["access_check_usd"] = (summ.get("access_check_usd") or {}).get(cond)
        out["api_retry_log_lines"] = (summ.get("api_retry_log_lines") or {}).get(cond)
        row = next((r for r in summ.get("final_rows", []) if r["instance_id"] == iid), None)
        if row:
            out.update({k: row.get(k) for k in ("api_calls", "agent_seconds", "model_query_seconds", "tool_seconds",
                                                 "command_timeouts")})
    for a in sorted((run_dir / cond).glob("attempt*")) if (run_dir / cond).exists() else []:
        traj = sh.read_json(a / iid / f"{iid}.traj.json") or sh.read_json(a / iid / f"{iid}.live.traj.json")
        st = traj_stats(traj)
        for k in ("prompt_tokens", "completion_tokens", "cached_tokens"):
            out[k] += st[k]
        started = sh.read_json(a / iid / "started.json")
        if a.name == d["last_attempt"] and started and st["t_last"]:
            out["agent_interval"] = [started["agent_started_at"], st["t_last"]]
    return out


def peak(intervals: list) -> int:
    events = sorted([(a, 1) for a, b in intervals] + [(b, -1) for a, b in intervals], key=lambda e: (e[0], e[1]))
    cur = best = 0
    for _, d in events:
        cur += d
        best = max(best, cur)
    return best


def iso(t):
    return datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if t else None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, required=True)
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--shard-count", type=int, default=0)
    args = ap.parse_args()
    m = sh.load_manifest(args.manifest)
    shards = sh.assign(m, args.shard_count or None)
    slots = [dict(s, shard=x["shard"]) for x in shards for s in x["slots"]]
    conds = [c["name"] for c in m["conditions"]]
    expected_n = len({t["id"] for t in m["instances"]}) * len(conds) - len(m.get("skip", []))

    n_prs = {t["id"]: t.get("n_prs") for t in m["instances"]}
    final, all_rows, duplicates = [], [], []
    for slot in slots:
        ds = sh.combo_dispatches(args.root, args.run_id, slot)
        by_tag = {d["tag"]: d for d in ds}
        rows = []
        for d in ds:
            score = d["score"] or {}
            src = by_tag.get(d["source_tag"]) if d["kind"] == "grade_only" else d
            af = agent_fields(args.root, args.run_id, slot, src) if src else {}
            if d["kind"] == "grade_only":   # the model was not called again: no new cost or tokens in this dispatch
                af = {**af, "cost_usd": 0.0, "prompt_tokens": 0, "completion_tokens": 0, "cached_tokens": 0, "agent_interval": None}
            meta = d["meta"]
            rows.append({
                "key": slot["key"], "instance_id": slot["instance_id"], "tier": slot.get("tier"), "shard": slot["shard"],
                "n_prs": n_prs.get(slot["instance_id"]),
                "condition": slot["condition"], "model": slot["model"], "tag": d["tag"], "kind": d["kind"],
                "outcome": sh.outcome_of(d["score"], bool(meta) or d["attempts"] > 0),
                "category": score.get("category"), "resolved": bool(score.get("resolved")) if score else None,
                "score": score.get("score") if score else None,
                "f2p": f"{score.get('f2p_passed')}/{score.get('f2p_total')}" if "f2p_total" in score else None,
                "p2p_not_passed": score.get("p2p_not_passed"), "unexpected_failures": score.get("unexpected_failures"),
                "task_version": score.get("task_version"), "eval_seconds": score.get("duration_s"),
                "patch_bytes": score.get("patch_bytes"), "patch_files_kept": score.get("patch_files_kept"),
                "patch_files_dropped": score.get("patch_files_dropped"), "patch_files_reverted": score.get("patch_files_reverted"),
                "grader_version": score.get("eval_version"), "infra_error": score.get("infra_error"),
                "exit_reason": meta.get("exit_reason"), "evidence_possibly_incomplete": meta.get("evidence_possibly_incomplete"),
                "code_sha": meta.get("code_sha"), "github_run_id": (meta.get("github") or {}).get("GITHUB_RUN_ID"),
                **af})
        all_rows += rows
        valid = [r for r in rows if r["outcome"] in ("resolved", "model_failure")]
        if len(valid) > 1:
            duplicates.append({"key": slot["key"], "tags": [r["tag"] for r in valid]})
        decisive = next((r for r in rows if r["outcome"] in ("resolved", "model_failure", "budget_exceeded")), None)
        final.append(decisive or (rows[-1] if rows else {
            "key": slot["key"], "instance_id": slot["instance_id"], "tier": slot.get("tier"), "shard": slot["shard"],
            "condition": slot["condition"], "model": slot["model"], "tag": None, "outcome": "missing"}))

    # shards
    shard_rows = []
    for p in sorted((args.root / "logs" / "actions" / args.run_id / "_shards").glob("*/shard-*")):
        meta, machine = sh.read_json(p / "shard_meta.json") or {}, sh.read_json(p / "machine.json") or {}
        tasks = meta.get("task_images") or {}
        shard_rows.append({
            "tag": p.parent.name, "shard": meta.get("shard", machine.get("shard")), "n_tasks": len(meta.get("tasks") or []),
            "n_slots_run": len(meta.get("slots") or {}), "started": meta.get("started"), "ended": meta.get("ended"),
            "seconds": round(meta["ended"] - meta["started"]) if meta.get("started") and meta.get("ended") else None,
            "cpus": machine.get("cpus"), "mem_gb": round(machine["mem_total_kb"] / 1048576, 1) if machine.get("mem_total_kb") else None,
            "limits": machine.get("limits"), "env_seconds": machine.get("env_seconds"),
            "base_image_seconds": round(sum(t.get("base_seconds") or 0 for t in tasks.values()), 1),
            "task_image_seconds": round(sum(t.get("task_image_seconds") or 0 for t in tasks.values()), 1),
            "reference_check_seconds": round(sum((t.get("reference") or {}).get("seconds") or 0 for t in tasks.values()), 1),
            "base_builds": sum(t.get("base_reused") is False for t in tasks.values()),
            "base_reuses": sum(bool(t.get("base_reused")) for t in tasks.values()),
            "freeze_ok": all(t.get("base_freeze_matches_expected") in (True, None) for t in tasks.values()),
            "disk_free_gb_end": meta.get("disk_free_gb_end"), "github_run_id": (meta.get("github") or {}).get("GITHUB_RUN_ID")})
    shard_iv = [[r["started"], r["ended"]] for r in shard_rows if r["started"] and r["ended"]]
    agent_iv = [r["agent_interval"] for r in all_rows if r.get("agent_interval")]

    def stats(rows: list[dict], every: list[dict]) -> dict:
        valid = [r for r in rows if r["outcome"] in ("resolved", "model_failure")]
        return {"expected": len(rows), "valid_scores": len(valid), "resolved": sum(r["outcome"] == "resolved" for r in rows),
                "model_failure": sum(r["outcome"] == "model_failure" for r in rows),
                "mean_score_over_valid": round(sum(r.get("score") or 0 for r in valid) / len(valid), 4) if valid else None,
                "exit_statuses": {s: sum(str(r.get("exit_status")) == s for r in rows) for s in sorted({str(r.get("exit_status")) for r in rows})},
                "ended_by_step_or_time_limit": sum(r.get("exit_status") in ("LimitsExceeded", "TimeExceeded") for r in rows),
                "api_retry_log_lines": sum(r.get("api_retry_log_lines") or 0 for r in every),
                "budget_exceeded": sum(r["outcome"] == "budget_exceeded" for r in rows),
                "infra_error": sum(r["outcome"] == "infra_error" for r in rows),
                "missing": sum(r["outcome"] == "missing" for r in rows),
                "api_cost_usd_estimate": round(sum(r.get("cost_usd") or 0 for r in every), 6),
                "prompt_tokens": sum(r.get("prompt_tokens") or 0 for r in every),
                "completion_tokens": sum(r.get("completion_tokens") or 0 for r in every),
                "api_calls": sum(r.get("api_calls") or 0 for r in rows),
                "agent_seconds": round(sum(r.get("agent_seconds") or 0 for r in rows), 1),
                "model_query_seconds": round(sum(r.get("model_query_seconds") or 0 for r in rows), 1),
                "tool_seconds": round(sum(r.get("tool_seconds") or 0 for r in rows), 1),
                "eval_seconds": round(sum(r.get("eval_seconds") or 0 for r in rows), 1)}

    per_model = {c: {"model": next(x["model"] for x in m["conditions"] if x["name"] == c),
                     "budget_usd_per_run": next(x["budget_usd"] for x in m["conditions"] if x["name"] == c),
                     **stats([r for r in final if r["condition"] == c], [r for r in all_rows if r["condition"] == c])}
                 for c in conds}
    tiers = sorted({t.get("tier") or "-" for t in m["instances"]})
    per_tier = {t: {c: stats([r for r in final if r["condition"] == c and (r.get("tier") or "-") == t], []) for c in conds}
                for t in tiers}
    by_task: dict[str, dict] = {}
    for r in final:
        by_task.setdefault(r["instance_id"], {})[r["condition"]] = r
    differ = {i: {c: (v[c].get("category") or v[c]["outcome"]) for c in conds if c in v} for i, v in by_task.items()
              if len({v[c]["outcome"] == "resolved" for c in conds if c in v}) > 1}
    review = [{"key": r["key"], "why": why} for r in final for why in [
        "; ".join(filter(None, [
            f"category {r.get('category')}" if r["outcome"] == "model_failure" else None,
            f"exit status {r.get('exit_status')}" if r.get("exit_status") not in (None, "Submitted") else None,
            f"files dropped by the path filter: {r.get('patch_files_dropped')}" if r.get("patch_files_dropped") else None,
            f"files reverted in the container: {r.get('patch_files_reverted')}" if r.get("patch_files_reverted") else None,
            "resolved here but not by every model" if r["outcome"] == "resolved" and r["instance_id"] in differ else None]))] if why]

    records = sum(r["outcome"] != "missing" for r in final)
    needs_rerun = [r["key"] for r in final if r["outcome"] in ("infra_error", "missing")]
    expect = m.get("expect") or {}
    expect_fail = {k: {"expected": v, "got": next((r.get("category") for r in final if r["key"] == k), None)}
                   for k, v in expect.items() if next((r.get("category") for r in final if r["key"] == k), None) != v}
    precheck = [sh.read_json(p) for p in sorted((args.root / "logs" / "actions" / args.run_id / "_precheck").glob("*/model_check_summary.json"))]
    integrity = {
        "expected_tasks": len({t["id"] for t in m["instances"]}), "expected_conditions": len(conds),
        "expected_combinations": expected_n, "assigned_unique_combinations": len({s["key"] for s in slots}),
        "combinations_with_a_record": records, "valid_model_scores": sum(r["outcome"] in ("resolved", "model_failure") for r in final),
        "budget_stops": [r["key"] for r in final if r["outcome"] == "budget_exceeded"],
        "infrastructure_failures": [r["key"] for r in final if r["outcome"] == "infra_error"],
        "missing": [r["key"] for r in final if r["outcome"] == "missing"], "needs_rerun": needs_rerun,
        "duplicate_valid_results": duplicates, "expectation_failures": expect_fail,
        "grader_versions_seen": sorted({r["grader_version"] for r in all_rows if r.get("grader_version")}),
        "code_shas_seen": sorted({r["code_sha"] for r in all_rows if r.get("code_sha")}),
        "complete": expected_n == len(slots) and not needs_rerun and not expect_fail}
    measured = {
        "max_overlapping_shards": peak(shard_iv), "max_overlapping_agents": peak(agent_iv),
        "first_shard_start": iso(min((a for a, _ in shard_iv), default=None)), "last_shard_end": iso(max((b for _, b in shard_iv), default=None)),
        "wall_seconds_first_shard_start_to_last_shard_end": round(max(b for _, b in shard_iv) - min(a for a, _ in shard_iv)) if shard_iv else None,
        "shard_seconds_sum": round(sum(b - a for a, b in shard_iv)), "shard_seconds_max": round(max((b - a for a, b in shard_iv), default=0)),
        "env_seconds_sum": round(sum(r["env_seconds"] or 0 for r in shard_rows), 1),
        "base_image_seconds_sum": round(sum(r["base_image_seconds"] for r in shard_rows), 1),
        "task_image_seconds_sum": round(sum(r["task_image_seconds"] for r in shard_rows), 1),
        "reference_check_seconds_sum": round(sum(r["reference_check_seconds"] for r in shard_rows), 1),
        "note": "Shard time runs from the start of environment preparation to the shard's last step; runner queueing, "
                "checkout and the plan/precheck/aggregate jobs are not included. Overlap is computed from recorded start/end times."}
    summary = {
        "run_id": args.run_id, "generated": iso(datetime.now(timezone.utc).timestamp()), "manifest": m["_path"],
        "manifest_sha256": m["_sha256"], "description": m.get("description"), "tier_note": m.get("tier_note"),
        "protocol": m.get("protocol"), "settings": m.get("settings"), "budget_note": m.get("budget_note"),
        "integrity": integrity, "measured": measured, "per_model": per_model, "per_tier": per_tier,
        "tasks_where_models_differ": differ, "patches_to_review": review,
        "api_cost_usd_estimate_runs": round(sum(r.get("cost_usd") or 0 for r in all_rows), 6),
        "api_cost_usd_estimate_prechecks": round(sum(x.get("cost_usd") or 0 for p in precheck if p for x in p["rows"]), 6),
        "api_cost_note": "Estimates from litellm's price table and the token usage reported by the providers, including "
                         "per-run access checks and every attempt. Not a provider invoice.",
        "sum_of_budgets_usd": round(sum(s["budget"] for s in slots), 2),
        "model_prechecks": precheck, "shards": shard_rows, "final_rows": final, "all_dispatch_rows": all_rows,
    }
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "summary.json").write_text(json.dumps(summary, indent=1))
    (args.out / "assignment.json").write_text(json.dumps({"run_id": args.run_id, "manifest": m["_path"],
                                                           "manifest_sha256": m["_sha256"], "shards": shards}, indent=1))

    def table(cols, rows):
        return ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)] + [
            "| " + " | ".join("" if r.get(c) is None else str(r[c]) for c in cols) + " |" for r in rows]

    i, me = integrity, measured
    md = [f"# GitHub Actions round {args.run_id}", "", m.get("description") or "", "",
          f"Generated {summary['generated']}; manifest `{m['_path']}`; code {i['code_shas_seen']}; grader {i['grader_versions_seen']}.", "",
          "## Completeness (not the workflow colour)", "",
          f"- Expected: {i['expected_tasks']} tasks x {i['expected_conditions']} conditions = {i['expected_combinations']} combinations "
          f"({i['assigned_unique_combinations']} unique in the assignment)",
          f"- With a record: {i['combinations_with_a_record']}; with a valid model score: **{i['valid_model_scores']}**",
          f"- Budget stops: {i['budget_stops'] or 'none'}",
          f"- Infrastructure failures: {i['infrastructure_failures'] or 'none'}",
          f"- Missing: {i['missing'] or 'none'}",
          f"- Needs rerun: {i['needs_rerun'] or 'none'}; duplicate valid results: {i['duplicate_valid_results'] or 'none'}",
          f"- Complete: **{'yes' if i['complete'] else 'no'}**" + (f"; expectation failures: {expect_fail}" if expect_fail else ""), "",
          "## Per model", ""]
    md += table(["condition", "model", "expected", "valid_scores", "resolved", "model_failure", "mean_score_over_valid",
                 "budget_exceeded", "infra_error", "missing", "ended_by_step_or_time_limit", "exit_statuses", "api_retry_log_lines",
                 "api_cost_usd_estimate", "prompt_tokens", "completion_tokens",
                 "agent_seconds", "eval_seconds"], [{"condition": c, **v} for c, v in per_model.items()])
    md += ["", "Infrastructure errors, budget stops and missing runs are not model failures. " + summary["api_cost_note"], "",
           "## Per tier (resolved / valid scores)", "", m.get("tier_note") or "", ""]
    md += table(["tier"] + conds, [{"tier": t, **{c: f"{v[c]['resolved']}/{v[c]['valid_scores']}" for c in conds}} for t, v in per_tier.items()])
    md += ["", "## Per task and model", ""]
    md += table(["instance_id", "n_prs", "tier", "shard", "condition", "outcome", "category", "score", "f2p", "p2p_not_passed", "unexpected_failures", "exit_status",
                 "attempts", "api_calls", "cost_usd", "prompt_tokens", "completion_tokens", "agent_seconds", "model_query_seconds",
                 "tool_seconds", "eval_seconds", "tag", "exit_reason"], sorted(final, key=lambda r: (r["instance_id"], conds.index(r["condition"]))))
    md += ["", "## Tasks on which the models differ", ""] + ([f"- {k}: {v}" for k, v in differ.items()] or ["none"])
    md += ["", "## Patches to review by hand", ""] + ([f"- {r['key']}: {r['why']}" for r in review] or ["none"])
    md += ["", "## Measured", "",
           f"- Max overlapping shards: {me['max_overlapping_shards']}; max overlapping agents: {me['max_overlapping_agents']}",
           f"- First shard start {me['first_shard_start']}, last shard end {me['last_shard_end']}: {me['wall_seconds_first_shard_start_to_last_shard_end']} s",
           f"- Shard time: sum {me['shard_seconds_sum']} s, longest {me['shard_seconds_max']} s",
           f"- Preparation (sum over shards): environment {me['env_seconds_sum']} s, base images {me['base_image_seconds_sum']} s, "
           f"task images {me['task_image_seconds_sum']} s, reference checks {me['reference_check_seconds_sum']} s",
           f"- API cost estimate: runs ${summary['api_cost_usd_estimate_runs']}, pre-launch model checks ${summary['api_cost_usd_estimate_prechecks']}; "
           f"sum of run budgets ${summary['sum_of_budgets_usd']}",
           f"- {me['note']}", "", "## Shards", ""]
    md += table(["tag", "shard", "n_tasks", "n_slots_run", "seconds", "cpus", "mem_gb", "env_seconds", "base_image_seconds",
                 "task_image_seconds", "reference_check_seconds", "base_builds", "base_reuses", "freeze_ok", "disk_free_gb_end"], shard_rows)
    if len(all_rows) > len([r for r in final if r["outcome"] != "missing"]):
        md += ["", "## All dispatches", ""] + table(["key", "tag", "kind", "outcome", "category", "attempts", "cost_usd", "exit_reason"], all_rows)
    (args.out / "summary.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))
    sys.exit(0 if integrity["complete"] else 1)


if __name__ == "__main__":
    main()
