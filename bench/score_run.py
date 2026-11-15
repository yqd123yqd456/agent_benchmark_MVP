#!/usr/bin/env python3
"""Grade every instance of one mini-swe-agent run directory and merge agent metadata.

Input : runs/<condition>/preds.json and runs/<condition>/<id>/<id>.traj.json
Output: results/<condition>/<id>/score.json, results/<condition>/results.jsonl, summary.json

Rules
  * Agent exit statuses Submitted / LimitsExceeded / TimeExceeded / RepeatedFormatError are
    model outcomes; their submission (possibly empty) is graded.
  * Any other exit status (API/auth/rate-limit errors, container start failures, ...) is an
    infrastructure error: the instance is NOT graded and gets category "infra_error".
  * An instance of the dataset without a prediction gets category "not_run".
  * Already graded instances are skipped unless --regrade is given.

Usage: python bench/score_run.py --run-dir runs/haiku --dataset dataset/dev/test.jsonl --jobs 2
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "eval"))
import evaluate as ev  # noqa: E402

MODEL_EXIT_STATUSES = {"Submitted", "LimitsExceeded", "TimeExceeded", "RepeatedFormatError"}


def agent_info(run_dir: Path, iid: str, preds: dict) -> dict:
    info: dict = {"instance_id": iid, "has_prediction": iid in preds, "exit_status": None, "api_calls": None,
                  "cost_usd": None, "agent_seconds": None, "model_name": None, "mini_version": None,
                  "step_limit": None, "cost_limit": None, "exception": None}
    traj_path = run_dir / iid / f"{iid}.traj.json"
    if traj_path.exists():
        traj = json.loads(traj_path.read_text())
        i = traj.get("info", {})
        info.update(exit_status=i.get("exit_status"), api_calls=i.get("model_stats", {}).get("api_calls"),
                    cost_usd=i.get("model_stats", {}).get("instance_cost"), mini_version=i.get("mini_version"),
                    model_name=i.get("config", {}).get("model", {}).get("model_name"),
                    step_limit=i.get("config", {}).get("agent", {}).get("step_limit"),
                    cost_limit=i.get("config", {}).get("agent", {}).get("cost_limit"),
                    exception=(i.get("exception_str") or None))
        stamps = [m["extra"]["timestamp"] for m in traj.get("messages", [])
                  if isinstance(m.get("extra"), dict) and "timestamp" in m["extra"]]
        if len(stamps) >= 2:
            # time from the first to the last model response (excludes container start-up)
            info["agent_seconds"] = round(max(stamps) - min(stamps), 1)
    return info


BUDGET_EXCEEDED = "budget_exceeded"  # process-level spending cap hit; neither a model nor an infra failure
ROW_KEYS = ("category", "resolved", "score", "f2p_passed", "f2p_total", "p2p_not_passed", "p2p_total",
            "patch_files_kept", "patch_files_dropped", "apply_mode", "infra_error", "duration_s")


def grade_instance(run_dir: Path, iid: str, preds: dict, results_dir: Path, hidden_root: Path, *,
                   workers: int = ev.DEFAULT_WORKERS, timeout: int = ev.DEFAULT_TIMEOUT,
                   cpus: str | None = None, memory: str | None = None,
                   regrade: bool = False) -> dict:
    """Grade one instance of a run directory (or reuse its score.json) and return a result row."""
    out = results_dir / iid
    info = agent_info(run_dir, iid, preds)
    score_path = out / "score.json"
    if score_path.exists() and not regrade:
        score = json.loads(score_path.read_text())
    elif not info["has_prediction"]:
        score = {"category": "not_run", "resolved": False, "score": 0.0, "is_model_failure": False}
    elif info["exit_status"] not in MODEL_EXIT_STATUSES:
        out.mkdir(parents=True, exist_ok=True)
        budget = "Global cost/call limit exceeded" in (info["exception"] or "")
        score = {"category": BUDGET_EXCEEDED if budget else ev.INFRA_ERROR, "resolved": False, "score": 0.0,
                 "is_model_failure": False,
                 "infra_error": f"agent exit_status={info['exit_status']}: {info['exception']}"}
        score_path.write_text(json.dumps(score, indent=2))
    else:
        patch = preds[iid].get("model_patch") or ""
        score = ev.evaluate(iid, patch, out, hidden_root, workers=workers, timeout=timeout,
                            cpus=cpus, memory=memory)
    row = {**info, **{k: score.get(k) for k in ROW_KEYS}}
    row["eval_seconds"] = row.pop("duration_s")
    row["submitted_patch"] = bool(info["has_prediction"] and (preds[iid].get("model_patch") or "").strip())
    return row


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run-dir", type=Path, required=True)
    ap.add_argument("--dataset", type=Path, required=True, help="dataset JSONL used for the run")
    ap.add_argument("--results-dir", type=Path, help="default: results/<run-dir name>")
    ap.add_argument("--hidden-root", type=Path, default=ROOT / "hidden")
    ap.add_argument("--jobs", type=int, default=1, help="instances graded in parallel")
    ap.add_argument("--workers", type=int, default=ev.DEFAULT_WORKERS, help="pytest workers per instance")
    ap.add_argument("--timeout", type=int, default=ev.DEFAULT_TIMEOUT)
    ap.add_argument("--cpus", help="Docker CPU cap per scoring container")
    ap.add_argument("--memory", help="Docker memory cap per scoring container")
    ap.add_argument("--regrade", action="store_true")
    args = ap.parse_args()

    results_dir = args.results_dir or ROOT / "results" / args.run_dir.name
    ids = [json.loads(l)["instance_id"] for l in args.dataset.read_text().splitlines() if l.strip()]
    preds_path = args.run_dir / "preds.json"
    preds = json.loads(preds_path.read_text()) if preds_path.exists() else {}

    def one(iid: str) -> dict:
        row = grade_instance(args.run_dir, iid, preds, results_dir, args.hidden_root, workers=args.workers,
                             timeout=args.timeout, regrade=args.regrade, cpus=args.cpus, memory=args.memory)
        print(json.dumps({k: row[k] for k in ("instance_id", "exit_status", "category", "score", "api_calls",
                                              "cost_usd")}), flush=True)
        return row

    with cf.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        rows = list(pool.map(one, ids))

    results_dir.mkdir(parents=True, exist_ok=True)
    with open(results_dir / "results.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    n = len(rows)
    costs = [r["cost_usd"] for r in rows if r["cost_usd"] is not None]
    summary = {
        "condition": args.run_dir.name, "n_instances": n,
        "resolved": sum(r["resolved"] for r in rows),
        "resolved_rate": round(sum(r["resolved"] for r in rows) / n, 4) if n else None,
        "mean_score": round(sum(r["score"] for r in rows) / n, 4) if n else None,
        "categories": dict(Counter(r["category"] for r in rows)),
        "exit_statuses": dict(Counter(str(r["exit_status"]) for r in rows)),
        "total_cost_usd": round(sum(costs), 4), "total_api_calls": sum(r["api_calls"] or 0 for r in rows),
        "agent_seconds_total": round(sum(r["agent_seconds"] or 0 for r in rows), 1),
        "eval_seconds_total": round(sum(r["eval_seconds"] or 0 for r in rows), 1),
        "note": "infra_error and not_run stay in the denominator; report them separately",
    }
    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
