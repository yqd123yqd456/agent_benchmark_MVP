#!/usr/bin/env python3
"""Offline reward analysis of the stored benchmark records (no Docker, no API).

Recomputes five rewards (rlenv/rewards.py) for every stored record and reports how sparse and how
informative each reward is, by model and task group.

Input : submission/results/per_task.csv      the 300 final records (100 tasks x 3 models)
        submission/results/all_records.csv   every stored run, for the repeated task x model pairs
        submission/tasks/manifest.json, submission/configs/final_protocol.json (eligibility rule)
        results/**/score.json, test_results.json (per-test statuses for the requirement reward)
        tasks/rounds/r4_composite_coverage.json (sub-requirement -> detecting tests)
Output: analysis/reward/out/rewards_per_record.csv, tables.json, tables.md, and figures if matplotlib is installed

Usage: python analysis/reward/analyze.py
"""
from __future__ import annotations

import csv
import json
import statistics as st
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "submission" / "scripts"))
from rlenv import rewards as rw  # noqa: E402
import summarize_results as sr  # noqa: E402  (only its eligibility rule is used)

OUT = Path(__file__).resolve().parent / "out"
MODELS = ("mini54", "luna", "haiku")
TIERS = ("normal", "hard", "composite")
REWARDS = ("binary", "partial", "regression_aware", "graded_score", "requirement")
EPS = 1e-9


def read_csv(p: Path) -> list[dict]:
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def read_json(p: Path):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def tier_of(task: dict) -> str:
    if task["kind"] != "single_pr":
        return "composite"
    return "hard" if task.get("tier") == "hard" else "normal"


def rewards_of(row: dict, task_id: str) -> tuple[dict, rw.Outcome]:
    """All rewards of one stored record. Counts come from the record table (already re-graded with the
    final grader); per-test statuses and the dropped-file list come from the stored grader files."""
    score = read_json(ROOT / row["score_file"]) or {}
    tests = read_json((ROOT / row["score_file"]).parent / "test_results.json")
    o = rw.outcome_from_record(row, tests)
    o = rw.Outcome(o.category, o.resolved, o.f2p_passed, o.f2p_total, o.p2p_not_passed, o.unexpected_failures, tests,
                   tuple(score.get("patch_files_dropped") or ()), tuple(score.get("patch_files_reverted") or ()))
    return rw.all_rewards(o, task_id), o


def summarize(values: list[float]) -> dict:
    n = len(values)
    if not n:
        return {"n": 0}
    return {"n": n, "mean": round(st.mean(values), 4),
            "zero_or_less_rate": round(sum(v <= EPS for v in values) / n, 4),
            "positive_coverage": round(sum(v > EPS for v in values) / n, 4),
            "full_rate": round(sum(v >= 1 - EPS for v in values) / n, 4),
            "strictly_between_0_and_1_rate": round(sum(EPS < v < 1 - EPS for v in values) / n, 4),
            "negative_rate": round(sum(v < -EPS for v in values) / n, 4)}


def md_table(cols: list[str], rows: list[dict]) -> list[str]:
    return ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)] + [
        "| " + " | ".join("" if r.get(c) is None else str(r[c]) for c in cols) + " |" for r in rows]


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = json.loads((ROOT / "submission" / "tasks" / "manifest.json").read_text(encoding="utf-8"))
    proto = json.loads((ROOT / "submission" / "configs" / "final_protocol.json").read_text(encoding="utf-8"))
    tasks = {t["task_id"]: t for t in manifest["tasks"]}
    conds = {c["name"]: c["model"] for c in proto["conditions"]}

    # ---------------------------------------------------------------- A. the 300 final records
    final = []
    for r in read_csv(ROOT / "submission" / "results" / "per_task.csv"):
        task = tasks[r["task_id"]]
        rewards, o = rewards_of(r, r["task_id"])
        final.append({"task_id": r["task_id"], "condition": r["condition"], "tier": tier_of(task), "group": task["group"],
                      "n_member_prs": task.get("n_member_prs"), "run_id": r["run_id"], "category": r["category"],
                      "stop_reason": r["stop_reason"], "f2p_passed": o.f2p_passed, "f2p_total": o.f2p_total,
                      "regression": o.regression, "no_test_run": o.no_test_run,
                      "touched_protected_paths": o.touched_protected_paths, **rewards})
    with open(OUT / "rewards_per_record.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(final[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(final)

    sparsity = []
    for m in MODELS:
        for tier in TIERS + ("all",):
            rows = [x for x in final if x["condition"] == m and (tier == "all" or x["tier"] == tier)]
            for rt in REWARDS:
                vals = [x[rt] for x in rows if x[rt] is not None]
                if vals:
                    sparsity.append({"model": m, "tier": tier, "reward": rt, **summarize(vals)})

    # ---------------------------------------------------------------- B. where granularity can come from
    per_task = {x["task_id"]: x for x in final}
    granularity = []
    for tier in TIERS:
        ft = [x["f2p_total"] for x in per_task.values() if x["tier"] == tier]
        granularity.append({"tier": tier, "tasks": len(ft), "one_target_test": sum(n == 1 for n in ft),
                            "two_or_three": sum(2 <= n <= 3 for n in ft), "four_or_more": sum(n >= 4 for n in ft),
                            "max_target_tests": max(ft),
                            "share_where_partial_equals_binary": round(sum(n == 1 for n in ft) / len(ft), 4)})
    req_counts = {t: {"with_detecting_tests": len(rw.requirements_of(t)), "without": len(rw.unverified_requirements_of(t)),
                      "target_tests": per_task[t]["f2p_total"]} for t in sorted(per_task) if rw.requirements_of(t)}

    # ---------------------------------------------------------------- C. where the rewards disagree
    partial_vs_graded = [{k: x[k] for k in ("task_id", "condition", "tier", "category", "f2p_passed", "f2p_total", "partial",
                                            "regression_aware", "graded_score")}
                         for x in final if abs(x["partial"] - x["graded_score"]) > EPS]
    test_vs_req = [{k: x[k] for k in ("task_id", "condition", "category", "f2p_passed", "f2p_total", "partial", "graded_score",
                                      "requirement")}
                   for x in final if x["requirement"] is not None]
    for x in test_vs_req:
        x["partial"], x["requirement"] = round(x["partial"], 4), round(x["requirement"], 4)
        x["difference_requirement_minus_partial"] = round(x["requirement"] - x["partial"], 4)
    coverage_gain = []
    for m in MODELS:
        for tier in TIERS:
            rows = [x for x in final if x["condition"] == m and x["tier"] == tier]
            n = len(rows)
            coverage_gain.append({
                "model": m, "tier": tier, "n": n,
                "binary_positive": sum(x["binary"] > EPS for x in rows),
                "graded_score_positive": sum(x["graded_score"] > EPS for x in rows),
                "partial_positive": sum(x["partial"] > EPS for x in rows),
                "requirement_positive": sum((x["requirement"] or 0) > EPS for x in rows) if tier == "composite" else None})

    # ---------------------------------------------------------------- D. repeated task x model pairs
    by_key = defaultdict(dict)
    for r in read_csv(ROOT / "submission" / "results" / "all_records.csv"):
        task = tasks.get(r["instance_id"])
        if not task or conds.get(r["condition"]) != r["model"]:
            continue
        runs = by_key[(r["instance_id"], r["condition"])]
        if r["run_id"] not in runs or int(r["attempt"]) > int(runs[r["run_id"]]["attempt"]):
            runs[r["run_id"]] = r
    groups = []
    for (tid, cond), runs in sorted(by_key.items()):
        elig = [r for r in runs.values() if sr.why_ineligible(r, tasks[tid], proto) is None]
        if len(elig) < 2:
            continue
        rewards = [rewards_of(r, tid)[0] for r in elig]
        g = {"task_id": tid, "condition": cond, "tier": tier_of(tasks[tid]), "n_runs": len(elig),
             "f2p_total": int(float(elig[0]["f2p_total"] or 0))}
        for rt in REWARDS:
            vals = [x[rt] for x in rewards if x[rt] is not None]
            g[rt] = [round(v, 4) for v in vals] if len(vals) == len(elig) else None
        groups.append(g)
    variance = []
    for m in MODELS + ("all",):
        for tier in TIERS + ("all",):
            gs = [g for g in groups if (m == "all" or g["condition"] == m) and (tier == "all" or g["tier"] == tier)]
            for rt in REWARDS:
                vs = [g[rt] for g in gs if g[rt]]
                if not vs:
                    continue
                zero_var = [v for v in vs if max(v) - min(v) <= EPS]
                variance.append({
                    "model": m, "tier": tier, "reward": rt, "groups": len(vs),
                    "zero_variance_groups": len(zero_var),
                    "zero_variance_rate": round(len(zero_var) / len(vs), 4),
                    "of_which_all_zero_or_less": sum(max(v) <= EPS for v in zero_var),
                    "of_which_all_full": sum(min(v) >= 1 - EPS for v in zero_var),
                    "informative_groups": len(vs) - len(zero_var),
                    "mean_within_group_std": round(st.mean(st.pstdev(v) for v in vs), 4)})
    informative_only_with_finer_reward = [
        {"task_id": g["task_id"], "condition": g["condition"], "tier": g["tier"], "binary": g["binary"], "partial": g["partial"],
         "graded_score": g["graded_score"], "requirement": g["requirement"]}
        for g in groups if g["binary"] and max(g["binary"]) - min(g["binary"]) <= EPS
        and any(g[rt] and max(g[rt]) - min(g[rt]) > EPS for rt in ("partial", "graded_score", "requirement"))]

    counts = {
        "final_records": len(final), "tasks": len(per_task),
        "records_without_test_run": dict(Counter(x["category"] for x in final if x["no_test_run"])),
        "records_with_regression": sum(x["regression"] for x in final),
        "records_where_partial_differs_from_graded_score": len(partial_vs_graded),
        "records_that_touched_protected_paths": sum(x["touched_protected_paths"] for x in final),
        "of_which_resolved": sum(x["touched_protected_paths"] and x["binary"] == 1 for x in final),
        "repeat_groups": len(groups), "repeat_group_sizes": dict(Counter(g["n_runs"] for g in groups)),
        "repeat_groups_by_model": dict(Counter(g["condition"] for g in groups)),
        "repeat_groups_by_tier": dict(Counter(g["tier"] for g in groups)),
        "repeat_groups_where_binary_differs": sum(bool(g["binary"]) and max(g["binary"]) != min(g["binary"]) for g in groups),
    }
    tables = {"counts": counts, "sparsity": sparsity, "granularity": granularity, "requirements_per_composite": req_counts,
              "positive_reward_counts": coverage_gain, "partial_vs_graded_score": partial_vs_graded,
              "composite_test_share_vs_requirement_share": test_vs_req, "repeat_groups": groups,
              "repeat_variance": variance, "groups_informative_only_with_a_finer_reward": informative_only_with_finer_reward}
    (OUT / "tables.json").write_text(json.dumps(tables, indent=1), encoding="utf-8", newline="\n")

    md = ["# Reward analysis tables", "", "Generated by `python analysis/reward/analyze.py` from the stored records. "
          "See `analysis/reward/REPORT.md` for the reading of these tables and their limits.", "",
          "## Counts", ""] + [f"- {k}: {v}" for k, v in counts.items()]
    md += ["", "## A. Sparsity by model, task tier and reward (300 final records)", "",
           "zero_or_less_rate + positive_coverage = 1. `requirement` exists for composite tasks only.", ""]
    md += md_table(["model", "tier", "reward", "n", "mean", "zero_or_less_rate", "positive_coverage", "full_rate",
                    "strictly_between_0_and_1_rate", "negative_rate"], sparsity)
    md += ["", "## A2. Number of records with a positive reward", ""]
    md += md_table(["model", "tier", "n", "binary_positive", "graded_score_positive", "partial_positive", "requirement_positive"], coverage_gain)
    md += ["", "## B. Target tests per task", ""]
    md += md_table(["tier", "tasks", "one_target_test", "two_or_three", "four_or_more", "max_target_tests",
                    "share_where_partial_equals_binary"], granularity)
    md += ["", "Sub-requirements per composite task (with / without detecting tests) and target tests:", ""]
    md += md_table(["task", "with_detecting_tests", "without", "target_tests"], [{"task": t, **v} for t, v in req_counts.items()])
    md += ["", "## C1. Records where `partial` and `graded_score` differ (target tests pass, but something regressed)", ""]
    md += md_table(["task_id", "condition", "tier", "category", "f2p_passed", "f2p_total", "partial", "regression_aware", "graded_score"],
                   [{**x, "partial": round(x["partial"], 4), "regression_aware": round(x["regression_aware"], 4)} for x in partial_vs_graded])
    md += ["", "## C2. Composite tasks: share of target tests vs share of sub-requirements (42 records)", ""]
    md += md_table(["task_id", "condition", "category", "f2p_passed", "f2p_total", "partial", "graded_score", "requirement",
                    "difference_requirement_minus_partial"], test_vs_req)
    md += ["", "## D. Repeated task x model pairs: within-group variance by reward", "",
           "A group is all eligible runs of one task by one model (2 or 3 runs). A zero-variance group gives no relative signal.", ""]
    md += md_table(["model", "tier", "reward", "groups", "zero_variance_groups", "zero_variance_rate", "of_which_all_zero_or_less",
                    "of_which_all_full", "informative_groups", "mean_within_group_std"], variance)
    md += ["", "Groups with no variance under `binary` but with variance under a finer reward:", ""]
    md += md_table(["task_id", "condition", "tier", "binary", "partial", "graded_score", "requirement"], informative_only_with_finer_reward) \
        if informative_only_with_finer_reward else ["none"]
    (OUT / "tables.md").write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed: figures skipped")
    else:
        fig, axes = plt.subplots(1, 3, figsize=(12, 3.6), sharey=True)
        shown = ("binary", "graded_score", "partial", "requirement")
        for ax, tier in zip(axes, TIERS):
            for i, rt in enumerate(shown):
                ys = [next((s["positive_coverage"] for s in sparsity if s["model"] == m and s["tier"] == tier and s["reward"] == rt), None)
                      for m in MODELS]
                xs = [j + (i - 1.5) * 0.2 for j in range(len(MODELS))]
                pts = [(x, y) for x, y in zip(xs, ys) if y is not None]
                if pts:
                    ax.bar([p[0] for p in pts], [p[1] for p in pts], width=0.2, label=rt)
            n = sum(x["tier"] == tier for x in per_task.values())
            ax.set_title(f"{tier} (n={n} tasks)")
            ax.set_xticks(range(len(MODELS)))
            ax.set_xticklabels(MODELS)
            ax.set_ylim(0, 1.05)
        axes[0].set_ylabel("share of runs with reward > 0")
        axes[-1].legend(fontsize=8, loc="lower right")
        fig.suptitle("Positive-reward coverage by reward definition (one run per task and model)")
        fig.tight_layout()
        fig.savefig(OUT / "positive_coverage.png", dpi=150)
        plt.close(fig)

        fig, ax = plt.subplots(figsize=(7, 3.6))
        rows = [v for v in variance if v["model"] != "all" and v["tier"] == "all" and v["reward"] in shown]
        for i, rt in enumerate(shown):
            pts = [(j + (i - 1.5) * 0.2, next((v["informative_groups"] / v["groups"] for v in rows if v["model"] == m and v["reward"] == rt), None))
                   for j, m in enumerate(MODELS)]
            pts = [p for p in pts if p[1] is not None]
            if pts:
                ax.bar([p[0] for p in pts], [p[1] for p in pts], width=0.2, label=rt)
        ax.set_xticks(range(len(MODELS)))
        ax.set_xticklabels([f"{m}\n({counts['repeat_groups_by_model'].get(m, 0)} groups)" for m in MODELS])
        ax.set_ylabel("share of repeat groups with\nnon-zero reward variance")
        ax.set_title("Repeated task x model pairs (2-3 runs each)")
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(OUT / "repeat_variance.png", dpi=150)
        plt.close(fig)
        print("figures written")
    print(json.dumps(counts, indent=1))


if __name__ == "__main__":
    main()
