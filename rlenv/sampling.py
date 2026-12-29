"""Task-sampling weights from recorded results (experimental).

`solve_rates` pools the stored runs of the chosen models per task and smooths the rate with one
pseudo-success and one pseudo-failure: (resolved + 1) / (runs + 2). `difficulty_weights` turns a rate p
into p * (1 - p), which is largest for tasks that are sometimes solved and sometimes not.

Most tasks have 3 to 6 stored runs in total across the three models, so these rates are coarse. They
describe how the benchmark models did, not how a new policy will do. Use them only on the training
split: weighting held-out tasks by their own outcomes would leak evaluation results into sampling.
"""
from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FINAL_CONDITIONS = ("mini54", "luna", "haiku")


def solve_rates(task_ids, conditions=FINAL_CONDITIONS) -> dict[str, dict]:
    want = set(task_ids)
    k, n = defaultdict(int), defaultdict(int)
    with open(ROOT / "submission" / "results" / "all_records.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["instance_id"] in want and r["condition"] in conditions and r["run_state"] == "completed":
                n[r["instance_id"]] += 1
                k[r["instance_id"]] += r["resolved"] == "True"
    return {t: {"runs": n[t], "resolved": k[t], "rate": (k[t] + 1) / (n[t] + 2)} for t in sorted(want)}


def difficulty_weights(task_ids, conditions=FINAL_CONDITIONS) -> dict[str, float]:
    return {t: v["rate"] * (1 - v["rate"]) for t, v in solve_rates(task_ids, conditions).items()}
