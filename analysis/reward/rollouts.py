#!/usr/bin/env python3
"""Within-task reward variance of the multi-rollout round (no Docker, no API).

Round r6: the 14 composite tasks x 8 independent rollouts of GPT-5.4 mini, every episode run through
rlenv.SQLGlotEnv. For each reward this script reports, per task, the 8 rewards, their mean and their
standard deviation, and over the 14 groups how many carry no relative signal (all 8 rewards equal).

Input : results/<round>/_summary/summary.json                    cost per run
        results/<round>/**/score.json, test_results.json         grader output per run
        runs/<round>/**/rlenv_episodes/*.jsonl                   episodes written by the environment
        submission/results/all_records.csv                       the earlier single run per task (r4c)
Output: analysis/reward/out/rollouts.md, rollouts.json, rollouts_per_run.csv, rollout_groups.png

Usage: python analysis/reward/rollouts.py [round_id]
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
from rlenv import rewards as rw  # noqa: E402
from rlenv import trajectory as tj  # noqa: E402

OUT = Path(__file__).resolve().parent / "out"
ROUND = sys.argv[1] if len(sys.argv) > 1 else "r6_rollouts_gha_20261229_054939"
EARLIER = "r4c_gha_20261116/"
# `requirement_graded` is defined here, not in rlenv/rewards.py: requirement share, 0 if anything regressed.
REWARDS = ("binary", "graded_score", "regression_aware", "partial", "requirement", "requirement_graded")
EPS = 1e-9


def read_json(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def md_table(cols: list[str], rows: list[dict]) -> list[str]:
    return ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)] + [
        "| " + " | ".join("" if r.get(c) is None else str(r[c]) for c in cols) + " |" for r in rows]


def fmt(v: float) -> str:
    return f"{v:.2f}".rstrip("0").rstrip(".") if v else "0"


def main() -> None:
    summary = read_json(ROOT / "results" / ROUND / "_summary" / "summary.json")
    cost = {(r["instance_id"], r["condition"]): float(r.get("cost_usd") or 0) for r in summary["final_rows"]}

    runs = []
    for score_file in sorted((ROOT / "results" / ROUND).glob("*/*/*/attempt*/*/score.json")):
        score = read_json(score_file)
        tests_file = score_file.parent / "test_results.json"
        tests = read_json(tests_file) if tests_file.exists() else None
        task, cond = score["instance_id"], score_file.parents[2].name
        o = rw.outcome_from_score(score, tests)
        r = rw.all_rewards(o, task)
        r["requirement_graded"] = None if r["requirement"] is None else (0.0 if o.regression else r["requirement"])
        runs.append({"instance_id": task, "condition": cond, "category": o.category, "f2p_passed": o.f2p_passed,
                     "f2p_total": o.f2p_total, "regression": o.regression, "cost_usd": cost.get((task, cond)),
                     **{k: r[k] for k in REWARDS}})
    assert runs, f"no score.json under results/{ROUND}"
    not_model = [r for r in runs if r["binary"] is None]

    groups = defaultdict(list)
    for r in runs:
        groups[r["instance_id"]].append(r)

    earlier = {}
    with open(ROOT / "submission" / "results" / "all_records.csv", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["run_id"].startswith(EARLIER) and row["condition"] == "mini54":
                earlier[row["instance_id"]] = row

    per_reward, per_task = [], []
    for name in REWARDS:
        stds, zero, means, distinct = [], 0, [], []
        for task, rs in sorted(groups.items()):
            vals = [r[name] for r in rs if r[name] is not None]
            sd = st.pstdev(vals)
            stds.append(sd)
            means.append(st.mean(vals))
            zero += sd <= EPS
            distinct.append(len({round(v, 6) for v in vals}))
        informative = len(groups) - zero
        total_cost = sum(r["cost_usd"] or 0 for r in runs)
        per_reward.append({
            "reward": name, "groups": len(groups), "zero_variance_groups": zero, "groups_with_variance": informative,
            "mean_within_group_std": round(st.mean(stds), 4), "median_within_group_std": round(st.median(stds), 4),
            "mean_distinct_values_per_group": round(st.mean(distinct), 2),
            "runs_with_positive_reward": sum((r[name] or 0) > EPS for r in runs),
            "runs_with_negative_reward": sum((r[name] or 0) < -EPS for r in runs),
            "mean_reward": round(st.mean(means), 4),
            "usd_per_group_with_variance": round(total_cost / informative, 2) if informative else None})

    for task, rs in sorted(groups.items()):
        rs = sorted(rs, key=lambda r: r["condition"])
        e = earlier.get(task, {})
        row = {"task": task.replace("sqlglot__", ""), "target_tests": rs[0]["f2p_total"],
               "requirements": len(rw.requirements_of(task) or []),
               "earlier_single_run": f"{e.get('f2p_passed', '?')}/{e.get('f2p_total', '?')}"
                                     + (" R" if e.get("category") in ("regression", "fail_and_regression") else ""),
               "target_tests_passed_r1_to_r8": " ".join(
                   ("-" if r["category"] in ("empty_patch", "eval_timeout") else str(r["f2p_passed"]))
                   + ("R" if r["regression"] else "") for r in rs),
               "regressing_runs": sum(r["regression"] for r in rs)}
        for name in ("binary", "graded_score", "partial", "requirement_graded"):
            vals = [r[name] for r in rs if r[name] is not None]
            row[f"std_{name}"] = round(st.pstdev(vals), 3)
        per_task.append(row)

    episodes = sorted((ROOT / "runs" / ROUND).glob("*/*/rlenv_episodes/*.jsonl"))
    invalid, steps = 0, 0
    for p in episodes:
        lines = tj.read_jsonl(p)
        steps += sum(1 for x in lines if x.get("type") == "step")
        try:
            problems = tj.validate(lines)
        except Exception as exc:  # a broken file is a finding, not a crash
            problems = [str(exc)]
        invalid += bool(problems)

    cats = Counter(r["category"] for r in runs)
    data = {"round": ROUND, "runs": len(runs), "not_a_model_outcome": len(not_model), "categories": dict(cats),
            "resolved": sum(r["binary"] == 1.0 for r in runs), "regressing_runs": sum(r["regression"] for r in runs),
            "runs_all_targets_pass_but_regress": sum(r["regression"] and r["partial"] >= 1 - EPS for r in runs),
            "cost_usd": round(sum(r["cost_usd"] or 0 for r in runs), 2),
            "episodes": {"files": len(episodes), "steps": steps, "invalid": invalid},
            "per_reward": per_reward, "per_task": per_task}

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "rollouts.json").write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")
    with open(OUT / "rollouts_per_run.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(runs[0]))
        w.writeheader()
        w.writerows(sorted(runs, key=lambda r: (r["instance_id"], r["condition"])))

    md = [f"# Multi-rollout round {ROUND}", "",
          f"{len(runs)} runs = {len(groups)} composite tasks x 8 rollouts of GPT-5.4 mini. "
          f"Resolved: {data['resolved']}. Categories: {dict(sorted(cats.items()))}. "
          f"Estimated API cost: ${data['cost_usd']}. Environment episodes: {len(episodes)} files, {steps} steps, "
          f"{invalid} invalid.", "", "## Per reward (14 groups of 8)", ""]
    md += md_table(list(per_reward[0]), per_reward)
    md += ["", "## Per task", "",
           "`target_tests_passed_r1_to_r8`: target tests passed in each rollout; `R` = the patch regresses, "
           "`-` = no test result (empty patch or evaluation timeout). `std_*`: population standard deviation "
           "of that reward over the 8 rollouts.", ""]
    md += md_table(list(per_task[0]), per_task)
    (OUT / "rollouts.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed: figure skipped")
    else:
        names = ("binary", "graded_score", "partial")
        colors = {"binary": "#666666", "graded_score": "#1f6fb4", "partial": "#d9822b"}
        tasks = sorted(groups)
        fig, ax = plt.subplots(figsize=(9, 3.8))
        width = 0.26
        for i, name in enumerate(names):
            sds = [st.pstdev([r[name] for r in groups[t]]) for t in tasks]
            ax.bar([x + (i - 1) * width for x in range(len(tasks))], sds, width, label=name, color=colors[name])
        ax.set_xticks(range(len(tasks)))
        ax.set_xticklabels([t.replace("sqlglot__", "") for t in tasks], rotation=60, ha="right", fontsize=8)
        ax.set_ylabel("std of reward over 8 rollouts")
        ax.set_title("Within-task reward spread, GPT-5.4 mini, 14 composite tasks")
        ax.legend(frameon=False)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        fig.tight_layout()
        fig.savefig(OUT / "rollout_groups.png", dpi=150)
        plt.close(fig)

    print("\n".join(md))


if __name__ == "__main__":
    main()
