#!/usr/bin/env python3
"""Build the final result tables from the manifest and the collected records.

Input : submission/tasks/manifest.json, submission/configs/final_protocol.json,
        submission/results/all_records.csv (written by collect_records.py)
Output: submission/results/per_task.csv   - one row per manifest slot x final condition (100 x 3)
        submission/results/summary.json   - coverage, strict resolved rate, groups, repeats, comparisons
        submission/results/summary.md     - the same as tables

The record of a task x condition is chosen by the rule in final_protocol.json (earliest eligible
run, never best-of). Every manifest slot stays in the denominator of the strict resolved rate.

Usage: python submission/scripts/summarize_results.py
"""
from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from math import comb, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SUB = ROOT / "submission"
VALID_REGRADE = {"not_needed", "not_needed_no_test_run", "offline_ok"}
LIMIT_STOPS = ("step_limit", "wall_time_limit", "cost_limit", "limit_unknown", "budget_stop", "format_error")
PER_TASK_FIELDS = ["slot", "task_id", "group", "kind", "tier", "n_member_prs", "condition", "model", "status", "category",
                   "stop_reason", "resolved", "score", "f2p_passed", "f2p_total", "p2p_not_passed", "unexpected_failures",
                   "grader_version", "regrade", "task_version", "run_id", "attempt", "api_calls", "cost_usd",
                   "agent_seconds", "eval_seconds", "other_eligible_records", "ineligible_records", "score_file",
                   "trajectory_file"]


def wilson(k: int, n: int) -> list[float] | None:
    if not n:
        return None
    z, p = 1.96, k / n
    c, h = (p + z * z / (2 * n)) / (1 + z * z / n), z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return [round(max(0.0, c - h), 3), round(min(1.0, c + h), 3)]


def sign_test(b: int, c: int) -> float | None:
    """Two-sided exact binomial (McNemar) p-value for b vs c discordant pairs."""
    n = b + c
    if not n:
        return None
    return round(min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n), 4)


def why_ineligible(r: dict, task: dict, proto: dict) -> str | None:
    lim = proto["limits_by_category"].get(task["kind"], {})
    if r["run_state"] != "completed":
        return "run not completed (aborted)"
    if r["runtime_protocol"] != proto["agent"]["runtime_protocol"]:
        return "older runtime protocol"
    if str(r["step_limit"]) != str(lim.get("step_limit")) or str(r["wall_time"]) != str(lim.get("wall_time")):
        return "different step or wall-time limit"
    if str(r["task_version"]) != str(task["task_version"]):
        return "different task version"
    if r["grader_version"] != proto["grader_version"] or r["regrade"] not in VALID_REGRADE:
        return "not gradable with the final grader from stored results"
    return None


def stats(rows: list[dict]) -> dict:
    """Aggregate per_task rows of one condition (or one condition within a group)."""
    n = len(rows)
    valid = [r for r in rows if r["status"] in ("resolved", "model_failure")]
    res = sum(r["status"] == "resolved" for r in rows)
    scores = [float(r["score"]) for r in valid if r["score"] not in ("", None)]
    num = lambda k: sum(float(r[k]) for r in valid if r[k] not in ("", None))  # noqa: E731
    return {
        "expected": n, "completed_with_valid_score": len(valid), "resolved": res,
        "model_failure": sum(r["status"] == "model_failure" for r in rows),
        "of_which_limit_or_format_stop": dict(Counter(r["stop_reason"] for r in valid if r["stop_reason"] in LIMIT_STOPS)),
        "failure_categories": dict(Counter(r["category"] for r in rows if r["status"] == "model_failure")),
        "infra_error": sum(r["status"] == "infra_error" for r in rows),
        "missing_run": sum(r["status"] == "missing" for r in rows),
        "pending_task": sum(r["status"] == "pending_task" for r in rows),
        "coverage": round(len(valid) / n, 4) if n else None,
        "strict_resolved_rate": round(res / n, 4) if n else None,
        "resolved_rate_over_valid": round(res / len(valid), 4) if valid else None,
        "resolved_rate_over_valid_wilson95": wilson(res, len(valid)),
        "mean_partial_score_over_valid": round(sum(scores) / len(scores), 4) if scores else None,
        "cost_usd_sum": round(num("cost_usd"), 4), "agent_seconds_sum": round(num("agent_seconds"), 1),
        "api_calls_sum": int(num("api_calls")),
    }


def main() -> None:
    manifest = json.loads((SUB / "tasks" / "manifest.json").read_text())
    proto = json.loads((SUB / "configs" / "final_protocol.json").read_text())
    records = list(csv.DictReader(open(SUB / "results" / "all_records.csv", encoding="utf-8")))
    conds = proto["conditions"]
    by_key = defaultdict(list)
    for r in records:
        by_key[(r["instance_id"], r["condition"])].append(r)

    per_task, repeats = [], []
    for slot, task in enumerate(manifest["tasks"], 1):
        for c in conds:
            row = dict.fromkeys(PER_TASK_FIELDS, "")
            row.update(slot=slot, task_id=task["task_id"], group=task["group"], kind=task["kind"], tier=task.get("tier", ""),
                       n_member_prs=task.get("n_member_prs", ""), condition=c["name"], model=c["model"])
            if task["selection"] == "pending":
                row["status"] = "pending_task"
                per_task.append(row)
                continue
            recs = [r for r in by_key.get((task["task_id"], c["name"]), []) if r["model"] == c["model"]]
            # Keep the last attempt of each run (earlier attempts ended with an infrastructure error).
            last = {}
            for r in recs:
                if r["run_id"] not in last or int(r["attempt"]) > int(last[r["run_id"]]["attempt"]):
                    last[r["run_id"]] = r
            # Pick rule (final_protocol.json): a GitHub Actions record first, then the earliest run.
            prefer_actions = proto["record_selection"].get("prefer_layout") == "actions_shard"
            elig = sorted((r for r in last.values() if why_ineligible(r, task, proto) is None),
                          key=lambda r: (prefer_actions and r["layout"] != "actions_shard", r["run_started_utc"], r["run_id"]))
            row["ineligible_records"] = "; ".join(sorted(f"{r['run_id']}: {why_ineligible(r, task, proto)}"
                                                         for r in last.values() if why_ineligible(r, task, proto)))
            if not elig:
                row["status"] = "missing"
                per_task.append(row)
                continue
            pick = elig[0]
            row.update({k: pick[k] for k in PER_TASK_FIELDS if k in pick and k not in ("slot", "task_id", "condition", "model")})
            row["other_eligible_records"] = "; ".join(f"{r['run_id']}: {r['category']}" for r in elig[1:])
            if len(elig) > 1:
                repeats.append({"task_id": task["task_id"], "condition": c["name"],
                                "used": {"run_id": pick["run_id"], "category": pick["category"]},
                                "not_used": [{"run_id": r["run_id"], "category": r["category"]} for r in elig[1:]],
                                "resolved_agrees": len({r["resolved"] for r in elig}) == 1})
            per_task.append(row)

    with open(SUB / "results" / "per_task.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=PER_TASK_FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(per_task)

    names = [c["name"] for c in conds]
    of = lambda rows, name: [r for r in rows if r["condition"] == name]  # noqa: E731
    groups = sorted({r["group"] for r in per_task})
    kinds = sorted({r["kind"] for r in per_task})
    tiers = sorted({(r["group"], r["tier"]) for r in per_task if r["status"] != "pending_task"})
    by_task = defaultdict(dict)
    for r in per_task:
        by_task[r["task_id"]][r["condition"]] = r
    full = {t: v for t, v in by_task.items() if all(v[n]["status"] in ("resolved", "model_failure") for n in names)}
    pattern = Counter("".join("1" if v[n]["status"] == "resolved" else "0" for n in names) for v in full.values())
    pattern_by_group = defaultdict(Counter)
    for t, v in full.items():
        pattern_by_group[v[names[0]]["group"]]["".join("1" if v[n]["status"] == "resolved" else "0" for n in names)] += 1
    pairs = {}
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            only_a = sum(v[a]["status"] == "resolved" and v[b]["status"] != "resolved" for v in full.values())
            only_b = sum(v[b]["status"] == "resolved" and v[a]["status"] != "resolved" for v in full.values())
            pairs[f"{a}_vs_{b}"] = {"tasks_compared": len(full), f"only_{a}_resolved": only_a, f"only_{b}_resolved": only_b,
                                    "exact_sign_test_p": sign_test(only_a, only_b)}

    overlap_singles = {t["task_id"] for t in manifest["tasks"]
                       if t.get("kind") == "single_pr" and t.get("overlaps_with_selected")}
    final_names = set(names)
    other = defaultdict(lambda: Counter())
    for r in records:
        if r["condition"] not in final_names and r["run_state"] == "completed":
            other[r["condition"] + " (" + r["model"] + ")"][r["status"]] += 1
    aborted = Counter(r["run_id"] for r in records if r["run_state"] != "completed")

    summary = {
        "status": "INCOMPLETE - pending tasks and missing runs are listed below" if any(
            r["status"] in ("pending_task", "missing", "infra_error") for r in per_task) else "complete",
        "manifest_status": manifest["status"],
        "protocol": {k: proto[k] for k in ("conditions", "agent", "limits_by_category", "grader_version", "record_selection", "denominators", "partial_score", "declared_note")},
        "expected_records": len(per_task),
        "records_with_valid_score": sum(r["status"] in ("resolved", "model_failure") for r in per_task),
        "overall": {n: stats(of(per_task, n)) for n in names},
        "sensitivity": {
            "note": "same rates on subsets; denominators are the tasks of the subset that have a valid score",
            "without_single_tasks_overlapping_a_composite": {n: stats([r for r in of(per_task, n) if r["task_id"] not in overlap_singles and r["status"] != "pending_task"]) for n in names},
            "without_early_development_tasks": {n: stats([r for r in of(per_task, n) if r["group"] != "single_dev_early" and r["status"] != "pending_task"]) for n in names},
            "without_both": {n: stats([r for r in of(per_task, n) if r["task_id"] not in overlap_singles and r["group"] != "single_dev_early" and r["status"] != "pending_task"]) for n in names},
        },
        "by_kind": {k: {n: stats([r for r in of(per_task, n) if r["kind"] == k]) for n in names} for k in kinds},
        "by_group": {g: {n: stats([r for r in of(per_task, n) if r["group"] == g]) for n in names} for g in groups},
        "by_group_and_tier": {f"{g}/{t}": {n: stats([r for r in of(per_task, n) if r["group"] == g and r["tier"] == t]) for n in names}
                              for g, t in tiers},
        "tasks_with_all_three_conditions_scored": len(full),
        "resolve_pattern_counts": {"order": names, "all_tasks": dict(sorted(pattern.items())),
                                   "by_group": {g: dict(sorted(c.items())) for g, c in sorted(pattern_by_group.items())}},
        "paired_comparisons": pairs,
        "paired_comparisons_note": "Exact sign test on discordant tasks, one run per task and model, no correction for the three comparisons; "
                                   "tasks were selected and partly tuned during development, so p-values are descriptive only.",
        "repeat_agreement": {"task_condition_pairs_with_repeats": len(repeats),
                             "pairs_where_resolved_differs_between_runs": sum(not r["resolved_agrees"] for r in repeats),
                             "details": repeats},
        "missing_runs": [f"{r['task_id']} x {r['condition']}" for r in per_task if r["status"] in ("missing", "infra_error")],
        "pending_tasks": sorted({r["task_id"] for r in per_task if r["status"] == "pending_task"}),
        "records_not_in_final_conditions": {k: dict(v) for k, v in sorted(other.items())},
        "records_of_aborted_runs_never_used": dict(aborted),
        "regrade_summary": dict(Counter(r["regrade"] for r in records)),
        "offline_regrade_changed_category": [f"{r['instance_id']} x {r['condition']} ({r['run_id']}): {r['orig_category']} -> {r['category']}"
                                             for r in records if r["regrade"].startswith("offline") and r["orig_category"] != r["category"]],
    }
    (SUB / "results" / "summary.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8", newline="\n")

    def table(title: str, block: dict) -> list[str]:
        out = [f"### {title}", "", "| slice | condition | expected | valid | resolved | model fail | limit/format stops | infra | missing | pending | "
               "strict rate | rate over valid (95% CI) | mean partial | cost USD | agent s |", "|" + "---|" * 15]
        for name, per in block.items():
            for n in names:
                s = per[n]
                ci = s["resolved_rate_over_valid_wilson95"]
                out.append(f"| {name} | {n} | {s['expected']} | {s['completed_with_valid_score']} | {s['resolved']} | {s['model_failure']} | "
                           f"{sum(s['of_which_limit_or_format_stop'].values())} | {s['infra_error']} | {s['missing_run']} | {s['pending_task']} | "
                           f"{s['strict_resolved_rate']} | {s['resolved_rate_over_valid']} {ci or ''} | {s['mean_partial_score_over_valid']} | "
                           f"{s['cost_usd_sum']} | {s['agent_seconds_sum']} |")
        return out + [""]

    md = ["# Results summary (generated by submission/scripts/summarize_results.py; do not edit)", "",
          f"**Status: {summary['status']}.** Manifest: {summary['manifest_status']}. Expected records: {summary['expected_records']}; "
          f"with a valid score: {summary['records_with_valid_score']}. Grader {proto['grader_version']}; one record per task x condition, "
          "earliest eligible run, never best-of.", ""]
    md += table("Overall (all manifest slots in the denominator)", {"all": summary["overall"]})
    md += table("Sensitivity: subsets of scored tasks (pending slots left out)",
                {k: v for k, v in summary["sensitivity"].items() if k != "note"})
    md += table("By task kind", summary["by_kind"])
    md += table("By group", summary["by_group"])
    md += table("By group and tier", summary["by_group_and_tier"])
    md += ["### Resolve patterns on tasks scored for all three conditions", "",
           f"Order of digits: {' / '.join(names)} (1 = resolved). Tasks compared: {len(full)}.", "", "| group | " + " | ".join(sorted(pattern)) + " |",
           "|---|" + "---|" * len(pattern)]
    for g, c in sorted(pattern_by_group.items()):
        md.append(f"| {g} | " + " | ".join(str(c.get(p, 0)) for p in sorted(pattern)) + " |")
    md += ["", "### Paired comparisons (descriptive)", "", "| pair | tasks | only first resolved | only second resolved | exact sign test p |", "|---|---|---|---|---|"]
    for k, v in pairs.items():
        vals = list(v.values())
        md.append(f"| {k} | {vals[0]} | {vals[1]} | {vals[2]} | {vals[3]} |")
    md += ["", summary["paired_comparisons_note"], "", "### Repeated runs (not used in any rate)", "",
           f"{len(repeats)} task x condition pairs have more than one eligible run; resolved/not-resolved differs in "
           f"{summary['repeat_agreement']['pairs_where_resolved_differs_between_runs']} of them.", ""]
    md += [f"- `{r['task_id']}` x {r['condition']}: used {r['used']['run_id']} = {r['used']['category']}; other "
           + ", ".join(f"{o['run_id']} = {o['category']}" for o in r["not_used"]) for r in repeats if not r["resolved_agrees"]]
    md += ["", "### Missing", "", f"- Pending tasks: {len(summary['pending_tasks'])}", f"- Missing runs on complete tasks: {len(summary['missing_runs'])}"]
    md += [f"  - {m}" for m in summary["missing_runs"]]
    md += ["", "### Records outside the three final conditions", ""] + [f"- {k}: {v}" for k, v in summary["records_not_in_final_conditions"].items()]
    md += ["", "### Records of aborted runs (never used)", ""] + [f"- {k}: {v} graded attempts" for k, v in aborted.items()]
    (SUB / "results" / "summary.md").write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")
    print(f"{summary['status']}: {summary['records_with_valid_score']} / {summary['expected_records']} records with a valid score")
    for n in names:
        s = summary["overall"][n]
        print(f"  {n}: valid {s['completed_with_valid_score']}, resolved {s['resolved']}, missing {s['missing_run']}, pending {s['pending_task']}")


if __name__ == "__main__":
    main()
