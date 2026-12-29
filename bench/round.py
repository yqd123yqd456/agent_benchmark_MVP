#!/usr/bin/env python3
"""Run one validation round: several models on the same few tasks, concurrently, then grade.

What it does, in order
  1. Pre-checks (git, CPU, memory, disk, Docker, task images, hidden material, API key presence).
  2. One minimal access check per model (plain + bash-tool request); its cost counts against the budget.
  3. Starts a resource monitor and one mini-swe-agent batch process per model at (nearly) the same time.
  4. Grades finished instances in a bounded asynchronous pool while agents run.
  5. Retries infrastructure errors only (new attempt directory each time), within the budget.
  6. Writes status.json continuously, and summary.json + report.md at the end.

Spending control
  * `--provider-budget` is a per-provider cap for the whole round (access check + all attempts).
  * Each batch process gets MSWEA_GLOBAL_COST_LIMIT = remaining provider budget (hard stop for the
    process; an instance stopped this way is recorded as `budget_exceeded`).
  * Each instance gets agent.cost_limit = 95% of the remaining budget / number of instances.
  * Both limits are checked before a request is sent, so the last request can overshoot slightly.

Usage (real models; keys must be in the environment):
  python bench/round.py --run-id r2_YYYYmmdd_HHMM --instances sqlglot__pr9088 sqlglot__pr8007 \
      --condition luna=openai/gpt-6-luna --condition haiku=anthropic/claude-haiku-5-5 \
      --provider-budget 1.5 --agent-workers 2 --eval-workers 1 --step-limit 40 --wall-time 900
Pipeline test without API calls (scripted agent, not a model):
  python bench/round.py --run-id test --instances ... --condition a=scripted --condition b=scripted \
      --scripted-config bench/configs/scripted_empty_submit.yaml
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
import shutil
import signal
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "bench"))
sys.path.insert(0, str(ROOT / "eval"))
import evaluate as ev  # noqa: E402
import score_run as sr  # noqa: E402

KEY_ENV = {"anthropic": "ANTHROPIC_API_KEY", "openai": "OPENAI_API_KEY", "gemini": "GEMINI_API_KEY",
           "openrouter": "OPENROUTER_API_KEY", "deepseek": "DEEPSEEK_API_KEY"}
MAX_ATTEMPTS = 3  # first attempt + at most two retries of infrastructure errors


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def log(msg: str) -> None:
    print(f"[{now()}] {msg}", flush=True)


def sh(cmd: list[str], timeout: int = 60) -> str:
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return (p.stdout or p.stderr).strip()
    except Exception as e:
        return f"ERROR {type(e).__name__}: {e}"


def read_json(path: Path):
    try:
        return json.loads(path.read_text())
    except (OSError, json.JSONDecodeError):
        return None


class Round:
    def __init__(self, args: argparse.Namespace):
        self.a = args
        self.run_root = ROOT / "runs" / args.run_id
        self.res_root = ROOT / "results" / args.run_id
        self.conds = {}
        for spec in args.condition:
            name, model = spec.split("=", 1)
            self.conds[name] = {"model": model, "provider": model.split("/", 1)[0] if "/" in model else "none",
                                "budget": getattr(args, "provider_budget", 1.5)}
        for spec in getattr(args, "budget", None) or []:  # per-condition override, e.g. sonnet=6
            name, usd = spec.split("=", 1)
            self.conds[name]["budget"] = float(usd)
        self.spent_check: dict[str, float] = {}       # condition -> USD spent on access checks
        self.attempts: dict[str, list[dict]] = {c: [] for c in self.conds}
        self.grading = {}
        self.grade_pool = ThreadPoolExecutor(max_workers=args.eval_jobs)
        self.t0 = time.time()

    # ---------------------------------------------------------------- paths / state
    def attempt_dir(self, cond: str, n: int) -> Path:
        return self.run_root / cond / f"attempt{n}"

    def result_dir(self, cond: str, n: int) -> Path:
        return self.res_root / cond / f"attempt{n}"

    def instance_cost(self, cond: str, n: int, iid: str) -> float:
        d = self.attempt_dir(cond, n) / iid
        for f in (d / f"{iid}.traj.json", d / f"{iid}.live.traj.json"):
            t = read_json(f)
            if t:
                return float(t.get("info", {}).get("model_stats", {}).get("instance_cost") or 0.0)
        return 0.0

    def provider_spent(self, cond: str) -> float:
        """USD spent by one condition: its access check plus every attempt of every instance."""
        total = self.spent_check.get(cond, 0.0)
        for att in self.attempts[cond]:
            total += sum(self.instance_cost(cond, att["n"], i) for i in att["instances"])
        return total

    # ---------------------------------------------------------------- 1. pre-checks
    def precheck(self) -> bool:
        a = self.a
        pc = {
            "time": now(), "hostname": sh(["hostname"]), "git_head": sh(["git", "-C", str(ROOT), "rev-parse", "HEAD"]),
            "git_branch": sh(["git", "-C", str(ROOT), "rev-parse", "--abbrev-ref", "HEAD"]),
            "git_dirty_files": len([l for l in sh(["git", "-C", str(ROOT), "status", "--porcelain"]).splitlines() if l]),
            "cpus": os.cpu_count(), "uname": sh(["uname", "-srm"]),
            "mem_total_kb": next((l.split()[1] for l in open("/proc/meminfo") if l.startswith("MemTotal")), None),
            "disk_free_gb": round(shutil.disk_usage(str(ROOT)).free / 1e9, 1),
            "docker": sh(["docker", "version", "--format", "{{.Server.Version}}"]),
            "python": sys.version.split()[0], "packages": sh([sys.executable, "-m", "pip", "freeze"]).splitlines(),
            "instances": {}, "keys": {}, "problems": [],
        }
        pc["packages"] = [p for p in pc["packages"] if p.lower().split("==")[0] in ("mini-swe-agent", "litellm", "datasets")]
        if pc["docker"].startswith("ERROR") or not pc["docker"]:
            pc["problems"].append("docker daemon not reachable")
        for iid in a.instances:
            hidden = ROOT / "hidden" / iid
            spec = read_json(hidden / "spec.json") or {}
            image = spec.get("image_name", "")
            img_id = sh(["docker", "image", "inspect", image, "--format", "{{.Id}}"]) if image else ""
            info = {"image": image, "image_present": img_id.startswith("sha256:"),
                    "hidden_files": all((hidden / f).exists() for f in ("tests.tar", "deleted.txt", "reference.patch")),
                    "n_f2p": len(spec.get("FAIL_TO_PASS", [])), "n_p2p": len(spec.get("PASS_TO_PASS", [])),
                    "validation_valid": spec.get("validation", {}).get("valid"),
                    "prompt": (ROOT / "tasks" / "prompts" / f"{iid}.md").exists()}
            pc["instances"][iid] = info
            for k in ("image_present", "hidden_files", "validation_valid", "prompt"):
                if not info[k]:
                    pc["problems"].append(f"{iid}: {k} is false")
        if not a.scripted_config:
            for cond, c in self.conds.items():
                env = KEY_ENV.get(c["provider"])
                present = bool(env and os.getenv(env))
                pc["keys"][env or c["provider"]] = "present" if present else "MISSING"   # presence only
                if not present:
                    pc["problems"].append(f"{cond}: environment variable {env} is not set in this process")
        (self.run_root / "precheck.json").write_text(json.dumps(pc, indent=2))
        log(f"precheck: cpus={pc['cpus']} docker={pc['docker']} disk_free={pc['disk_free_gb']}GB keys={pc['keys']} "
            f"problems={pc['problems']}")
        return not pc["problems"]

    # ---------------------------------------------------------------- 2. model access
    def check_models(self) -> None:
        for cond, c in self.conds.items():
            out = self.run_root / f"model_check_{cond}.json"
            p = subprocess.run([sys.executable, str(ROOT / "bench" / "check_model.py"), "--model", c["model"],
                                "--out", str(out)], capture_output=True, text=True, timeout=300)
            rec = read_json(out) or {"ok": False, "checks": [], "total_cost_usd": 0.0,
                                     "launcher_error": (p.stderr or "")[-500:]}
            self.spent_check[cond] = self.spent_check.get(cond, 0.0) + rec.get("total_cost_usd", 0.0)
            c["access_ok"] = bool(rec.get("ok")) and bool(rec.get("tool_calling_ok"))
            errs = [f"{x['check']}: {x.get('error_type')}: {x.get('error', '')[:200]}" for x in rec["checks"] if not x["ok"]]
            log(f"model check {cond} ({c['model']}): ok={rec.get('ok')} tool_calling={rec.get('tool_calling_ok')} "
                f"cost=${rec.get('total_cost_usd', 0):.6f} errors={errs}")

    # ---------------------------------------------------------------- 3. launch
    def launch(self, cond: str, instances: list[str]) -> dict | None:
        a, c = self.a, self.conds[cond]
        n = len(self.attempts[cond]) + 1
        remaining = c["budget"] - self.provider_spent(cond)
        if not a.scripted_config and remaining < 0.02:
            log(f"{cond}: provider budget exhausted (remaining ${remaining:.4f}); not launching attempt {n}")
            return None
        run_dir = self.attempt_dir(cond, n)
        run_dir.mkdir(parents=True, exist_ok=True)
        per_instance = round(0.95 * remaining / len(instances), 4) if not a.scripted_config else 0
        cfg = {"agent": {"step_limit": a.step_limit, "wall_time_limit_seconds": a.wall_time,
                         "cost_limit": per_instance},
               "environment": {"run_args": ["--rm", "--network", "none", "--cpus", str(a.agent_cpus),
                                            "--memory", a.agent_memory, "--pids-limit", "1024"]}}
        cfg_path = run_dir / "round_overrides.yaml"
        cfg_path.write_text(json.dumps(cfg, indent=2))  # JSON is valid YAML
        cmd = [sys.executable, str(ROOT / "bench" / "mini_swebench_live.py"),
               "--subset", str(ROOT / "dataset" / a.run_id), "--split", "test",
               "--filter", "^(" + "|".join(instances) + ")$",
               "-c", str(ROOT / "bench" / "configs" / "sqlglot.yaml"), "-c", str(cfg_path)]
        if a.scripted_config:
            cmd += ["-c", str(a.scripted_config)]
        for extra in a.extra_config or []:   # merged last, e.g. rlenv/harness_env.yaml
            cmd += ["-c", str(extra)]
        cmd += ["-m", c["model"], "-w", str(a.agent_workers), "-o", str(run_dir)]
        env = dict(os.environ, MSWEA_SILENT_STARTUP="1", MSWEA_CONFIGURED="true", PYTHONUNBUFFERED="1")
        if not a.scripted_config:
            env["MSWEA_GLOBAL_COST_LIMIT"] = f"{remaining:.4f}"
        with open(self.run_root / "commands.txt", "a") as f:
            f.write(f"# {now()} {cond} attempt{n} MSWEA_GLOBAL_COST_LIMIT={env.get('MSWEA_GLOBAL_COST_LIMIT', '-')}\n"
                    + " ".join(cmd) + "\n")
        out = open(run_dir / "agent.stdout.log", "w")
        proc = subprocess.Popen(cmd, cwd=ROOT, env=env, stdout=out, stderr=subprocess.STDOUT, start_new_session=True)
        att = {"n": n, "instances": instances, "proc": proc, "launched_at": time.time(), "ended_at": None,
               "global_cost_limit": env.get("MSWEA_GLOBAL_COST_LIMIT"), "instance_cost_limit": per_instance}
        self.attempts[cond].append(att)
        log(f"launched {cond} attempt{n} pid={proc.pid} instances={instances} workers={a.agent_workers} "
            f"cost_limit/instance=${per_instance} global=${env.get('MSWEA_GLOBAL_COST_LIMIT', '-')}")
        return att

    # ---------------------------------------------------------------- 4. status + grading
    def rows(self) -> list[dict]:
        rows = []
        for cond, c in self.conds.items():
            for att in self.attempts[cond]:
                run_dir, res_dir = self.attempt_dir(cond, att["n"]), self.result_dir(cond, att["n"])
                preds = read_json(run_dir / "preds.json") or {}
                for iid in att["instances"]:
                    d = run_dir / iid
                    started = read_json(d / "started.json")
                    final, live = d / f"{iid}.traj.json", d / f"{iid}.live.traj.json"
                    traj = read_json(final) or read_json(live) or {}
                    info = traj.get("info", {})
                    score = read_json(res_dir / iid / "score.json")
                    t_start = started["agent_started_at"] if started else None
                    t_end = final.stat().st_mtime if final.exists() else None
                    last = max([p.stat().st_mtime for p in (final, live, d / "started.json") if p.exists()], default=None)
                    if score:
                        phase = "graded"
                    elif (cond, att['n'], iid) in self.grading:
                        phase = "grading"
                    elif iid in preds:
                        phase = "awaiting_grade"
                    elif started:
                        phase = "agent_running"
                    elif att["proc"].poll() is None:
                        phase = "starting"
                    else:
                        phase = "not_started"
                    iso = lambda t: datetime.fromtimestamp(t, timezone.utc).strftime("%H:%M:%S") if t else None  # noqa: E731
                    rows.append({
                        "condition": cond, "model": c["model"], "instance_id": iid, "attempt": att["n"], "phase": phase,
                        "agent_start_utc": iso(t_start), "agent_end_utc": iso(t_end), "last_update_utc": iso(last),
                        "agent_seconds": round((t_end or time.time()) - t_start, 1) if t_start else None,
                        "api_calls": info.get("model_stats", {}).get("api_calls"),
                        "runtime_protocol": info.get("runtime_protocol"),
                        "timing": info.get("timing"),
                        "model_query_seconds": round(info.get("timing", {}).get("model_query_seconds", 0), 2)
                            if "timing" in info else None,
                        "tool_seconds": round(info.get("timing", {}).get("tool_seconds", 0), 2)
                            if "timing" in info else None,
                        "command_timeouts": info.get("timing", {}).get("command_timeouts"),
                        "cost_usd": info.get("model_stats", {}).get("instance_cost"),
                        "exit_status": info.get("exit_status") if final.exists() else None,
                        "submitted_patch": bool((preds.get(iid, {}).get("model_patch") or "").strip()) if iid in preds else None,
                        "category": score.get("category") if score else None,
                        "resolved": score.get("resolved") if score else None,
                        "f2p": f"{score.get('f2p_passed')}/{score.get('f2p_total')}" if score and "f2p_total" in score else None,
                        "p2p_not_passed": score.get("p2p_not_passed") if score else None,
                        "eval_seconds": score.get("duration_s") if score else None,
                        "infra_error": (score.get("infra_error") or "")[:300] if score else None,
                        "_t_start": t_start, "_t_end": t_end,
                    })
        return rows

    def write_status(self) -> list[dict]:
        rows = self.rows()
        status = {"run_id": self.a.run_id, "updated": now(), "elapsed_s": round(time.time() - self.t0),
                  "spent_usd": {c: round(self.provider_spent(c), 6) for c in self.conds},
                  "budget_per_provider_usd": {c: v["budget"] for c, v in self.conds.items()},
                  "rows": [{k: v for k, v in r.items() if not k.startswith("_")} for r in rows]}
        tmp = self.run_root / "status.json.tmp"
        tmp.write_text(json.dumps(status, indent=1))
        tmp.replace(self.run_root / "status.json")
        return rows

    def grade_pending(self, schedule: bool = True) -> int:
        # Only the coordinator owns this map; worker threads write separate result directories.
        for key, future in list(self.grading.items()):
            if not future.done():
                continue
            cond, n, iid = key
            try:
                row = future.result()
                log(f"graded {cond} attempt{n} {iid}: category={row['category']} eval_s={row['eval_seconds']}")
            except Exception as exc:
                out = self.result_dir(cond, n) / iid
                out.mkdir(parents=True, exist_ok=True)
                (out / "score.json").write_text(json.dumps({
                    "category": ev.INFRA_ERROR, "resolved": False, "score": 0,
                    "is_model_failure": False, "infra_error": f"grader exception: {type(exc).__name__}: {exc}"}))
                log(f"grading failed {key}: {type(exc).__name__}")
            del self.grading[key]
        if not schedule:
            return 0
        submitted = 0
        for cond in self.conds:
            for att in self.attempts[cond]:
                run_dir, res_dir = self.attempt_dir(cond, att["n"]), self.result_dir(cond, att["n"])
                preds = read_json(run_dir / "preds.json") or {}
                for iid in att["instances"]:
                    if len(self.grading) >= self.a.eval_jobs:
                        return submitted
                    key = (cond, att['n'], iid)
                    if iid in preds and key not in self.grading and not (res_dir / iid / "score.json").exists():
                        # Predictions and final trajectory are written separately by upstream.
                        if not (run_dir / iid / f"{iid}.traj.json").exists():
                            if att["proc"].poll() is None:
                                continue
                        self.grading[key] = self.grade_pool.submit(
                            sr.grade_instance, run_dir, iid, preds, res_dir, ROOT / "hidden",
                            workers=self.a.eval_workers, timeout=self.a.eval_timeout,
                            cpus=self.a.eval_cpus, memory=self.a.eval_memory)
                        submitted += 1
        return submitted

    def wait_and_grade(self) -> None:
        while True:
            running = False
            for cond in self.conds:
                for att in self.attempts[cond]:
                    if att["ended_at"] is None:
                        if att["proc"].poll() is None:
                            running = True
                        else:
                            att["ended_at"] = time.time()
                            log(f"{cond} attempt{att['n']} process exited rc={att['proc'].returncode}")
            graded = self.grade_pending()
            self.write_status()
            if not running and not graded and not self.grading:
                break
            time.sleep(self.a.poll_seconds)

    # ---------------------------------------------------------------- 6. summary
    def summarize(self) -> None:
        rows = self.rows()
        final: dict[tuple[str, str], dict] = {}
        for r in rows:  # last attempt wins
            key = (r["condition"], r["instance_id"])
            if key not in final or r["attempt"] > final[key]["attempt"]:
                final[key] = r
        # measured concurrency from agent intervals
        events = []
        for r in rows:
            if r["_t_start"]:
                events += [(r["_t_start"], 1), (r["_t_end"] or time.time(), -1)]
        cur = peak = 0
        for _, d in sorted(events):
            cur += d
            peak = max(peak, cur)
        # measured concurrency and resources from monitor samples
        mon = {"samples": 0, "max_agent_containers": 0, "max_load1": 0.0, "min_mem_available_mb": None,
               "max_container_cpu_pct": 0.0, "max_container_mem": None}
        mem_rank = 0.0
        mp = self.run_root / "monitor.jsonl"
        if mp.exists():
            for line in mp.read_text().splitlines():
                try:
                    s = json.loads(line)
                except json.JSONDecodeError:
                    continue
                mon["samples"] += 1
                cs = [c for c in s["containers"] if "name" in c]
                mon["max_agent_containers"] = max(mon["max_agent_containers"],
                                                  sum(c["name"].startswith("minisweagent-") for c in cs))
                mon["max_load1"] = max(mon["max_load1"], s["load1"])
                if s["mem_available_mb"] is not None:
                    mon["min_mem_available_mb"] = min(mon["min_mem_available_mb"] or 10**9, s["mem_available_mb"])
                for c in cs:
                    try:
                        mon["max_container_cpu_pct"] = max(mon["max_container_cpu_pct"], float(c["cpu_pct"]))
                        v, unit = float(c["mem"][:-3]), c["mem"][-3:]
                        mb = v * {"KiB": 1 / 1024, "MiB": 1, "GiB": 1024}.get(unit, 0)
                        if mb > mem_rank:
                            mem_rank, mon["max_container_mem"] = mb, c["mem"]
                    except (ValueError, KeyError):
                        pass
        retries = {}
        for cond in self.conds:
            n = 0
            for att in self.attempts[cond]:
                f = self.attempt_dir(cond, att["n"]) / "agent.stdout.log"
                if f.exists():
                    n += f.read_text(errors="replace").count("Retrying")
            retries[cond] = n
        providers = list(self.conds)
        expected = [(c, i) for c in self.conds for i in self.a.instances]
        summary = {
            "run_id": self.a.run_id, "finished": now(), "wall_seconds": round(time.time() - self.t0),
            "expected_combinations": len(expected),
            "missing_combinations": [f"{c}/{i}" for c, i in expected if (c, i) not in final],
            "max_concurrent_agents_from_intervals": peak, "monitor": mon, "api_retry_log_lines": retries,
            "spent_usd": {p: round(self.provider_spent(p), 6) for p in providers},
            "access_check_usd": {p: round(v, 6) for p, v in self.spent_check.items()},
            "total_spent_usd": round(sum(self.provider_spent(p) for p in providers), 6),
            "settings": {k: (str(v) if isinstance(v, Path) else v) for k, v in vars(self.a).items()},
            "final_rows": [{k: v for k, v in final[k_].items() if not k.startswith("_")} for k_ in sorted(final)],
            "all_attempt_rows": [{k: v for k, v in r.items() if not k.startswith("_")} for r in rows],
            "per_condition": {},
        }
        for cond, c in self.conds.items():
            fr = [final[(cond, i)] for i in self.a.instances if (cond, i) in final]
            summary["per_condition"][cond] = {
                "model": c["model"], "access_ok": c.get("access_ok"), "n": len(fr),
                "submitted": sum(r["exit_status"] == "Submitted" for r in fr),
                "resolved": sum(bool(r["resolved"]) for r in fr),
                "infra_or_budget": sum(r["category"] in (ev.INFRA_ERROR, sr.BUDGET_EXCEEDED, None) for r in fr),
                "api_calls": sum(r["api_calls"] or 0 for r in fr),
                "cost_usd_final_attempts": round(sum(r["cost_usd"] or 0 for r in fr), 6),
                "agent_seconds": round(sum(r["agent_seconds"] or 0 for r in fr), 1),
                "eval_seconds": round(sum(r["eval_seconds"] or 0 for r in fr), 1),
                "model_query_seconds": round(sum(r["model_query_seconds"] or 0 for r in fr), 2),
                "tool_seconds": round(sum(r["tool_seconds"] or 0 for r in fr), 2),
                "command_timeouts": sum(r["command_timeouts"] or 0 for r in fr),
            }
        (self.run_root / "summary.json").write_text(json.dumps(summary, indent=1))

        cols = ["condition", "instance_id", "attempt", "exit_status", "submitted_patch", "category", "resolved", "f2p",
                "p2p_not_passed", "api_calls", "cost_usd", "agent_seconds", "model_query_seconds",
                "tool_seconds", "command_timeouts", "eval_seconds"]
        md = [f"# Round {self.a.run_id}", "",
              f"Finished {summary['finished']}; wall time {summary['wall_seconds']} s; total API cost "
              f"${summary['total_spent_usd']:.4f} (per provider: {summary['spent_usd']}).", "",
              "## Final result per model and task", "", "| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
        for r in summary["final_rows"]:
            md.append("| " + " | ".join("" if r[c] is None else str(r[c]) for c in cols) + " |")
        md += ["", "## Per model", "", "| condition | model | tasks | submitted | resolved | infra/budget | calls | cost USD | agent s | eval s |",
               "|---|---|---|---|---|---|---|---|---|---|"]
        for cond, s in summary["per_condition"].items():
            md.append(f"| {cond} | {s['model']} | {s['n']} | {s['submitted']} | {s['resolved']} | {s['infra_or_budget']} | "
                      f"{s['api_calls']} | {s['cost_usd_final_attempts']} | {s['agent_seconds']} | {s['eval_seconds']} |")
        md += ["", "## Concurrency and resources (measured)", "",
               f"- Max concurrent agents (from per-task start/end times): {peak}",
               f"- Max agent containers seen by the monitor: {mon['max_agent_containers']} ({mon['samples']} samples)",
               f"- Max 1-min load: {mon['max_load1']}; min available memory: {mon['min_mem_available_mb']} MB; "
               f"max container CPU: {mon['max_container_cpu_pct']}%; max container memory: {mon['max_container_mem']}",
               f"- API retry log lines per condition: {retries}",
               f"- Missing model/task combinations: {summary['missing_combinations'] or 'none'}", "",
               "Infrastructure errors and budget stops are not model failures and are listed separately above.",
               "Two development tasks are far too few to estimate a resolve rate for the final benchmark.", ""]
        if len(rows) > len(final):
            md += ["## All attempts", "", "| " + " | ".join(cols + ["infra_error"]) + " |", "|" + "---|" * (len(cols) + 1)]
            for r in rows:
                md.append("| " + " | ".join("" if r[c] is None else str(r[c]) for c in cols + ["infra_error"]) + " |")
        (self.run_root / "report.md").write_text("\n".join(md) + "\n")
        log(f"summary written: {self.run_root / 'report.md'}")

    # ---------------------------------------------------------------- main flow
    def run(self) -> int:
        a = self.a
        if self.run_root.exists() and any(self.run_root.iterdir()):
            log(f"run directory {self.run_root} already exists; choose a new --run-id")
            return 2
        self.run_root.mkdir(parents=True)
        (self.run_root / "round_args.json").write_text(json.dumps(
            {k: (str(v) if isinstance(v, Path) else v) for k, v in vars(a).items()}, indent=1))
        subprocess.run([sys.executable, str(ROOT / "tasks" / "make_dataset.py"), "--name", a.run_id, "--ids",
                        *a.instances], check=True, stdout=subprocess.DEVNULL)
        if not self.precheck():
            log("pre-check failed; nothing was launched (see precheck.json)")
            return 3
        if not a.scripted_config:
            self.check_models()
            if not all(c.get("access_ok") for c in self.conds.values()):
                log("model access check failed; no agents launched because all conditions must be ready")
                self.write_status()
                self.summarize()
                (self.run_root / "DONE").write_text(now() + "\n")
                return 4
        # Async grading leaves the coordinator free to refresh status each poll.
        monitor = subprocess.Popen([sys.executable, str(ROOT / "bench" / "monitor.py"), "--out",
                                    str(self.run_root / "monitor.jsonl"), "--interval", "5"],
                                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            for cond, c in self.conds.items():
                if a.scripted_config or c.get("access_ok"):
                    self.launch(cond, list(a.instances))
                else:
                    log(f"{cond}: model access check failed; condition not launched (no substitute model is used)")
            self.wait_and_grade()
            for _ in range(MAX_ATTEMPTS - 1):
                launched = False
                for cond in self.conds:
                    if not self.attempts[cond]:
                        continue
                    last = self.attempts[cond][-1]
                    res_dir = self.result_dir(cond, last["n"])
                    retry = [i for i in last["instances"]
                             if (read_json(res_dir / i / "score.json") or {}).get("category", ev.INFRA_ERROR) == ev.INFRA_ERROR]
                    if retry and len(self.attempts[cond]) < MAX_ATTEMPTS:
                        log(f"{cond}: retrying infrastructure errors {retry}")
                        launched = bool(self.launch(cond, retry)) or launched
                if not launched:
                    break
                self.wait_and_grade()
        finally:
            for cond in self.conds:
                for att in self.attempts[cond]:
                    if att["proc"].poll() is None:
                        os.killpg(att["proc"].pid, signal.SIGTERM)
            self.grade_pool.shutdown(wait=True)
            self.grade_pending(schedule=False)
            monitor.terminate()
            self.write_status()
            self.summarize()
        (self.run_root / "DONE").write_text(now() + "\n")
        return 0


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--instances", nargs="+", required=True)
    ap.add_argument("--condition", action="append", required=True, help="name=litellm_model, repeatable")
    ap.add_argument("--provider-budget", type=float, default=1.5, help="default USD cap per condition for the whole round")
    ap.add_argument("--budget", action="append", help="per-condition cap, name=usd (overrides --provider-budget)")
    ap.add_argument("--agent-workers", type=int, default=2, help="concurrent tasks per model process")
    ap.add_argument("--agent-cpus", default="1", help="CPU cap of each agent container")
    ap.add_argument("--agent-memory", default="3g")
    ap.add_argument("--eval-workers", type=int, default=1, help="pytest workers used by the grader")
    ap.add_argument("--eval-jobs", type=int, default=1, help="concurrent scoring containers (independent of pytest workers)")
    ap.add_argument("--eval-cpus", default="1", help="CPU cap per scoring container")
    ap.add_argument("--eval-memory", default="3g", help="Memory cap per scoring container")
    ap.add_argument("--eval-timeout", type=int, default=ev.DEFAULT_TIMEOUT)
    ap.add_argument("--step-limit", type=int, default=40)
    ap.add_argument("--wall-time", type=int, default=900)
    ap.add_argument("--poll-seconds", type=float, default=10)
    ap.add_argument("--scripted-config", type=Path, help="pipeline test: scripted agent config, no API calls")
    ap.add_argument("--extra-config", type=Path, action="append",
                    help="additional agent config file merged after the others (repeatable)")
    args = ap.parse_args()
    if args.eval_jobs < 1 or args.eval_workers < 1 or args.agent_workers < 1 or args.poll_seconds <= 0:
        ap.error("worker counts and poll interval must be positive")
    sys.exit(Round(args).run())


if __name__ == "__main__":
    main()
