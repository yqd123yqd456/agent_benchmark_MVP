#!/usr/bin/env python3
"""Sharded GitHub Actions execution of a round manifest (tasks x models).

A shard is one runner that handles 2-3 tasks. On it, strictly one after another:
  environment once -> per task: image once, reference check once -> per model: agent in a new
  container, then grading in another new container -> evidence of that task x model is uploaded.

Subcommands (all driven by the manifest; nothing here is specific to a task count):
  plan           assignment of tasks to shards, slot list per shard, resume decisions, job matrix
  model-check    one access + tool-calling check per model before any shard starts
  env            prepare the runner once (machine record, locked host packages, sqlglot clone)
  slot           run slot K of this shard (one task x model): image/reference if needed, run, clean up
  finalize       record of slot K, credential scan, stage the evidence for upload (always runs)
  shard-finalize record of the shard itself
  merge          merge downloaded artifact directories into one evidence tree

Evidence layout (same as the earlier one-job-per-combination layout):
  runs/<run>/<key>/<tag>/...      results/<run>/<key>/<tag>/...      logs/actions/<run>/<key>/<tag>/...
with key = <instance>__<condition> and tag = dispatch tag (d1, d2, ...). Nothing is overwritten:
a re-dispatch uses a new tag.

API keys: only `slot` and `model-check` receive them, and they pass exactly one provider key to
the harness process that calls that provider. Every other subprocess (docker build, grading,
reference check) gets an environment without keys or GitHub tokens.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "eval"))
import evaluate as ev  # noqa: E402

KEY_ENV = {"anthropic": "ANTHROPIC_API_KEY", "openai": "OPENAI_API_KEY"}
SECRET_ENV = ("OPENAI_API_KEY", "ANTHROPIC_API_KEY", "CLAUDE_API_KEY", "GH_TOKEN", "GITHUB_TOKEN",
              "ACTIONS_RUNTIME_TOKEN", "ACTIONS_ID_TOKEN_REQUEST_TOKEN")
CREDENTIAL = re.compile(r"sk-ant-[A-Za-z0-9_-]{8,}|sk-proj-[A-Za-z0-9_-]{8,}|sk-[A-Za-z0-9]{32,}|"
                        r"x-api-key: *[A-Za-z0-9]|Bearer [A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{30,}")
TIER_WEIGHT = {"hard": 3, "mid": 2, "early": 2, "easy": 1}
MODEL_EXIT_STATUSES = {"Submitted", "LimitsExceeded", "TimeExceeded", "RepeatedFormatError"}
BUDGET_EXCEEDED = "budget_exceeded"
VALID = {ev.RESOLVED} | ev.MODEL_FAILURES
STATE = ROOT / ".shard_state.json"
PLAN = ROOT / "plan"


class Infra(Exception):
    """A failure of the infrastructure (not of a model)."""


# ------------------------------------------------------------------ small helpers
def read_json(p: Path):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, json.JSONDecodeError):
        return None


def write_json(p: Path, obj) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, indent=1))


def clean_env(**extra: str) -> dict:
    env = {k: v for k, v in os.environ.items() if k not in SECRET_ENV}
    env.update(extra)
    return env


def run(cmd: list[str], log: Path | None = None, *, env: dict | None = None, timeout: float | None = None,
        echo: bool = True) -> tuple[int, str]:
    """Run a command without keys in its environment (unless `env` is given). Returns (rc, output)."""
    p = subprocess.run(cmd, cwd=ROOT, env=env or clean_env(), capture_output=True, text=True, timeout=timeout)
    out = (p.stdout or "") + (p.stderr or "")
    if log:
        log.parent.mkdir(parents=True, exist_ok=True)
        with open(log, "a") as f:
            f.write(f"$ {' '.join(cmd)}\n{out}\n[exit {p.returncode}]\n")
    if echo:
        print(out[-3000:], flush=True)
    return p.returncode, out


def set_output(**kv: str) -> None:
    out = os.getenv("GITHUB_OUTPUT")
    if out:
        with open(out, "a") as f:
            for k, v in kv.items():
                f.write(f"{k}={v}\n")


def tag_order(tag: str):
    m = re.search(r"(\d+)$", tag)
    return (int(m.group(1)) if m else 0, tag)


def docker_ids(*name_filters: str) -> list[str]:
    ids: list[str] = []
    for n in name_filters:
        rc, out = run(["docker", "ps", "-aq", "--filter", f"name={n}"], echo=False)
        ids += out.split()
    return ids


def disk_free_gb() -> float:
    return round(shutil.disk_usage(str(ROOT)).free / 1e9, 1)


# ------------------------------------------------------------------ manifest + assignment
def load_manifest(path: str | Path) -> dict:
    m = json.loads((ROOT / path).read_text())
    m["_path"] = str(path)
    m["_sha256"] = hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
    for c in m["conditions"]:
        c["provider"] = c["model"].split("/", 1)[0] if "/" in c["model"] else "none"
    return m


def assign(manifest: dict, shard_count: int | None = None) -> list[dict]:
    """Deterministic assignment: every task to exactly one shard, heavy tasks spread out.

    Tasks are sorted by (tier weight, size of the reference change, id) and dealt to the shards in
    snake order, so shard sizes differ by at most one and the largest tasks land on different shards.
    The order of the conditions is rotated per task so shards do not all start with the same provider.
    """
    n = shard_count or manifest["shard_count"]
    insts = list(manifest["instances"])
    if manifest.get("instance_order") != "as_listed":
        insts.sort(key=lambda t: (-TIER_WEIGHT.get(t.get("tier"), 2), -t.get("src_lines_changed", 0), t["id"]))
    n = min(n, len(insts))
    shards = [{"shard": i, "tasks": [], "slots": []} for i in range(n)]
    for idx, t in enumerate(insts):
        r, c = divmod(idx, n)
        shards[c if r % 2 == 0 else n - 1 - c]["tasks"].append(dict(t))
    conds, skip = manifest["conditions"], set(manifest.get("skip", []))
    for sh in shards:
        for pos, t in enumerate(sh["tasks"]):
            k = (sh["shard"] + pos) % len(conds) if manifest.get("rotate_conditions", True) else 0
            order = conds[k:] + conds[:k]
            t["order"] = [c["name"] for c in order]
            for c in order:
                key = f"{t['id']}__{c['name']}"
                if key in skip:
                    continue
                sh["slots"].append({"key": key, "instance_id": t["id"], "tier": t.get("tier"), "condition": c["name"],
                                    "model": c["model"], "provider": c["provider"], "budget": c["budget_usd"],
                                    "scripted_config": c.get("scripted_config"), "action": "agent"})
        for i, s in enumerate(sh["slots"]):
            s["slot"] = i + 1
            s["last_for_task"] = i + 1 == len(sh["slots"]) or sh["slots"][i + 1]["instance_id"] != s["instance_id"]
    keys = [s["key"] for sh in shards for s in sh["slots"]]
    want = {f"{t['id']}__{c['name']}" for t in manifest["instances"] for c in conds} - skip
    assert len(keys) == len(set(keys)) and set(keys) == want, "assignment has duplicates or omissions"
    assert sorted(t["id"] for sh in shards for t in sh["tasks"]) == sorted(t["id"] for t in manifest["instances"])
    return shards


# ------------------------------------------------------------------ evidence state of one task x model
def combo_dispatch(root: Path, run_id: str, slot: dict, tag: str) -> dict:
    """What one dispatch (tag) left behind for one task x model."""
    key, iid, cond = slot["key"], slot["instance_id"], slot["condition"]
    run_dir, res_dir = root / "runs" / run_id / key / tag, root / "results" / run_id / key / tag
    log_dir = root / "logs" / "actions" / run_id / key / tag
    meta = read_json(log_dir / "job_meta.json") or {}
    d = {"tag": tag, "meta": meta, "score": None, "kind": meta.get("action") or "agent", "attempts": 0,
         "last_attempt": None, "traj": None, "patch": None, "exit_status": None, "source_tag": None,
         "summary": read_json(run_dir / "summary.json")}
    go = res_dir / "grade_only" / iid / "score.json"
    if go.exists():
        d.update(kind="grade_only", score=read_json(go),
                 source_tag=(read_json(log_dir / "resume_source.json") or {}).get("source_tag"))
        return d
    attempts = sorted((run_dir / cond).glob("attempt*"), key=lambda p: int(p.name[7:])) if (run_dir / cond).exists() else []
    d["attempts"] = len(attempts)
    if attempts:
        a = attempts[-1]
        d["last_attempt"] = a.name
        d["traj"] = read_json(a / iid / f"{iid}.traj.json")
        d["exit_status"] = ((d["traj"] or {}).get("info") or {}).get("exit_status")
        d["score"] = read_json(res_dir / cond / a.name / iid / "score.json")
        preds = read_json(a / "preds.json") or {}
        if iid in preds and d["exit_status"] in MODEL_EXIT_STATUSES:
            d["patch"] = preds[iid].get("model_patch") or ""
    return d


def outcome_of(score: dict | None, has_record: bool) -> str:
    """Exactly one of: resolved / model_failure / budget_exceeded / infra_error / missing."""
    cat = (score or {}).get("category")
    if cat == ev.RESOLVED:
        return "resolved"
    if cat in ev.MODEL_FAILURES:
        return "model_failure"
    if cat == BUDGET_EXCEEDED:
        return "budget_exceeded"
    return "infra_error" if (score or has_record) else "missing"


def combo_dispatches(root: Path, run_id: str, slot: dict) -> list[dict]:
    tags = {p.name for base in ("runs", "results", "logs/actions")
            for p in (root / base / run_id / slot["key"]).glob("*") if p.is_dir()}
    return [combo_dispatch(root, run_id, slot, t) for t in sorted(tags, key=tag_order)]


def resume_action(dispatches: list[dict]) -> tuple[str, dict | None]:
    """skip (a valid or budget-stopped result exists) / grade_only (a submitted patch was never scored) / agent."""
    for d in dispatches:
        if outcome_of(d["score"], True) in ("resolved", "model_failure", "budget_exceeded"):
            return "skip", d
    for d in reversed(dispatches):
        if d["kind"] == "agent" and d["patch"] is not None:
            return "grade_only", d
    return "agent", None


# ------------------------------------------------------------------ plan
def cmd_plan(a) -> int:
    m = load_manifest(a.manifest)
    shards = assign(m, a.shard_count or None)
    only = {k.strip() for k in a.only.split(",") if k.strip()}
    all_keys = {s["key"] for sh in shards for s in sh["slots"]}
    problems = [f"--only names unknown job {k}" for k in sorted(only - all_keys)]
    resume_root = Path(a.resume_root) if a.resume_root else None
    (PLAN / "resume").mkdir(parents=True, exist_ok=True)
    counts = {"agent": 0, "grade_only": 0, "skip": 0}
    for sh in shards:
        for s in sh["slots"]:
            iid = s["instance_id"]
            for f in (f"tasks/instances/{iid}.json", f"tasks/prompts/{iid}.md", f"hidden/{iid}/spec.json",
                      f"hidden/{iid}/tests.tar", f"hidden/{iid}/reference.patch"):
                if not (ROOT / f).exists():
                    problems.append(f"{s['key']}: {f} is missing at this commit")
            if only and s["key"] not in only:
                s["action"], s["skip_reason"] = "skip", "not selected by --only"
            elif resume_root:
                act, d = resume_action(combo_dispatches(resume_root, a.run_id, s))
                s["action"] = act
                if act == "skip":
                    s["skip_reason"] = f"result already recorded in dispatch {d['tag']}: {(d['score'] or {}).get('category')}"
                elif act == "grade_only":
                    s["source_tag"] = d["tag"]
                    (PLAN / "resume" / f"{s['key']}.patch").write_text(d["patch"], encoding="utf-8", newline="\n")
            counts[s["action"]] += 1
        sh["active"] = any(s["action"] != "skip" for s in sh["slots"])
    real = sorted({KEY_ENV.get(s["provider"], s["provider"]) for sh in shards for s in sh["slots"]
                   if s["action"] == "agent" and not s["scripted_config"]})
    keys = {k: os.getenv(f"HAS_{k}", "false") == "true" for k in real}
    problems += [f"Actions secret for {k} is not set" for k, ok in keys.items() if not ok]
    if ev.EVAL_VERSION != m["protocol"]["grader_version"]:
        problems.append(f"grader version is {ev.EVAL_VERSION}, manifest expects {m['protocol']['grader_version']}")
    budget = sum(s["budget"] for sh in shards for s in sh["slots"] if s["action"] == "agent")
    plan = {"run_id": a.run_id, "tag": a.tag, "manifest": m["_path"], "manifest_sha256": m["_sha256"],
            "code_sha": run(["git", "rev-parse", "HEAD"], echo=False)[1].strip(), "created": time.time(),
            "grader_version": ev.EVAL_VERSION, "excluded_tests": sorted(ev.EXCLUDED_TESTS),
            "shard_count": len(shards), "counts": counts, "sum_of_budgets_usd": round(budget, 2),
            "needs_api": bool(real), "keys_present": keys, "problems": problems, "shards": shards}
    write_json(PLAN / "assignment.json", plan)
    print(f"## Plan {a.run_id} / {a.tag}\n\n{len(shards)} shards, {len(all_keys)} task x model combinations: "
          f"{counts['agent']} to run, {counts['grade_only']} to grade only, {counts['skip']} skipped. "
          f"Sum of budgets of the runs to start: ${budget:.2f}. Keys (presence only): {keys}\n")
    print("| shard | tasks (tier) | slots in order |\n|---|---|---|")
    for sh in shards:
        print(f"| {sh['shard']} | " + ", ".join(f"{t['id'].replace('sqlglot__', '')} ({t.get('tier')})" for t in sh["tasks"]) + " | "
              + " ".join(f"{s['instance_id'].replace('sqlglot__', '').replace('pr', '', 1)}/{s['condition']}" + ("" if s["action"] == "agent" else f"[{s['action']}]")
                         for s in sh["slots"]) + " |")
    for p in problems:
        print(f"\nPROBLEM: {p}")
    matrix = {"include": [{"shard": sh["shard"], "label": f"shard-{sh['shard']:02d}"} for sh in shards if sh["active"]]}
    set_output(matrix=json.dumps(matrix), count=str(len(matrix["include"])), real="true" if real else "false")
    return 1 if problems else 0


# ------------------------------------------------------------------ model access check
def cmd_model_check(a) -> int:
    m = load_manifest(a.manifest)
    out_dir = ROOT / "logs" / "actions" / a.run_id / "_precheck" / a.tag
    ok_all, rows = True, []
    for c in m["conditions"]:
        if c.get("scripted_config"):
            continue
        key = KEY_ENV.get(c["provider"])
        env = clean_env(**({key: os.environ.get(key, "")} if key else {}))
        out = out_dir / f"model_check_{c['name']}.json"
        p = subprocess.run([str(ROOT / ".venv/bin/python"), "bench/check_model.py", "--model", c["model"], "--out", str(out)],
                           cwd=ROOT, env=env, capture_output=True, text=True, timeout=300)
        rec = read_json(out) or {"ok": False, "checks": [], "launcher_error": (p.stderr or "")[-500:]}
        ok = bool(rec.get("ok")) and bool(rec.get("tool_calling_ok"))
        ok_all &= ok
        errs = [f"{x['check']}: {x.get('error_type')}: {(x.get('error') or x.get('cost_error') or '')[:200]}"
                for x in rec.get("checks", []) if not x.get("ok") or x.get("cost_error")]
        rows.append({"condition": c["name"], "model": c["model"], "ok": ok, "tool_calling_ok": rec.get("tool_calling_ok"),
                     "served_models": sorted({x.get("served_model") for x in rec.get("checks", []) if x.get("served_model")}),
                     "cost_usd": rec.get("total_cost_usd"), "errors": errs or rec.get("launcher_error")})
        print(json.dumps(rows[-1]), flush=True)
    write_json(out_dir / "model_check_summary.json", {"ok": ok_all, "rows": rows, "time": time.time()})
    return 0 if ok_all else 1


# ------------------------------------------------------------------ env (once per shard)
def shard_log_dir(run_id: str, tag: str, shard: int) -> Path:
    return ROOT / "logs" / "actions" / run_id / "_shards" / tag / f"shard-{shard:02d}"


def cmd_env(a) -> int:
    log_dir = shard_log_dir(a.run_id, a.tag, a.shard)
    log_dir.mkdir(parents=True, exist_ok=True)
    plan = read_json(PLAN / "assignment.json")
    m = load_manifest(plan["manifest"])
    s, t0 = m["settings"], time.time()
    cpus = os.cpu_count() or 1
    mem_kb = int(next(l.split()[1] for l in open("/proc/meminfo") if l.startswith("MemTotal")))
    max_mb = mem_kb * 60 // 100 // 1024
    eval_cpus = min(int(s["eval_cpus"]), cpus)
    limits = {"eval_cpus": str(eval_cpus), "eval_workers": min(int(s["eval_workers"]), eval_cpus),
              "eval_memory": f"{min(int(s['eval_memory'].rstrip('g')) * 1024, max_mb)}m",
              "agent_cpus": str(min(int(s["agent_cpus"]), cpus)),
              "agent_memory": f"{min(int(s['agent_memory'].rstrip('g')) * 1024, max_mb)}m",
              "requested": {k: s[k] for k in ("eval_cpus", "eval_workers", "eval_memory", "agent_cpus", "agent_memory")},
              "note": "agent and grading containers never run at the same time on a shard"}
    timings = {}
    t = time.time()
    rc, _ = run([sys.executable, "-m", "venv", ".venv"], log_dir / "env.log")
    rc2, _ = run([".venv/bin/pip", "-q", "install", "-r", "requirements-host.lock.txt"], log_dir / "env.log")
    timings["host_packages_s"] = round(time.time() - t, 1)
    t = time.time()
    rc3 = 0
    if not (ROOT / ".cache/sqlglot").exists():
        rc3, _ = run(["git", "clone", "-q", "https://github.com/tobymao/sqlglot", ".cache/sqlglot"], log_dir / "env.log")
    timings["sqlglot_clone_s"] = round(time.time() - t, 1)
    freeze = run([".venv/bin/pip", "freeze"], echo=False)[1]
    (log_dir / "host_pip_freeze.txt").write_text(freeze)
    lock = {l.strip().lower() for l in (ROOT / "requirements-host.lock.txt").read_text().splitlines() if "==" in l}
    have = {l.strip().lower() for l in freeze.splitlines() if "==" in l}
    machine = {
        "shard": a.shard, "cpus": cpus, "mem_total_kb": mem_kb, "uname": run(["uname", "-srm"], echo=False)[1].strip(),
        "disk_free_gb": disk_free_gb(), "docker_server": run(["docker", "version", "--format", "{{.Server.Version}}"], echo=False)[1].strip(),
        "docker_info": run(["docker", "info", "--format", "{{.Driver}} cgroup{{.CgroupVersion}} ncpu={{.NCPU}} mem={{.MemTotal}}"], echo=False)[1].strip(),
        "images_present_at_start": run(["docker", "images", "--format", "{{.Repository}}:{{.Tag}} {{.ID}}", "sqlglot-bench*"], echo=False)[1].split("\n"),
        "runner": {k: os.getenv(k) for k in ("RUNNER_NAME", "RUNNER_OS", "RUNNER_ARCH", "ImageOS", "ImageVersion")},
        "git_head": run(["git", "rev-parse", "HEAD"], echo=False)[1].strip(), "python": sys.version.split()[0],
        "host_lock_missing": sorted(lock - have), "limits": limits, "timings": timings,
        "env_seconds": round(time.time() - t0, 1), "env_ok": rc == rc2 == rc3 == 0 and not (lock - have),
    }
    write_json(log_dir / "machine.json", machine)
    write_json(STATE, {"run_id": a.run_id, "tag": a.tag, "shard": a.shard, "started": t0, "env_ok": machine["env_ok"],
                       "limits": limits, "bases": {}, "tasks": {}, "slots": {}})
    print(json.dumps(machine))
    return 0 if machine["env_ok"] else 1


# ------------------------------------------------------------------ images + reference (once per task)
def image_id(name: str) -> str | None:
    rc, out = run(["docker", "image", "inspect", name, "--format", "{{.Id}}"], echo=False)
    return out.strip() if rc == 0 and out.strip().startswith("sha256:") else None


def base_freeze(name: str) -> list[str]:
    rc, out = run(["docker", "run", "--rm", "--network", "none", name, "cat", "/pip-freeze.txt"], echo=False)
    return sorted({l.strip() for l in out.splitlines() if "==" in l}) if rc == 0 else []


def build_selector(iid: str) -> list[str]:
    """build_task.py arguments that select the task: a window of PRs (sqlglot__wA_B) or a single PR (sqlglot__prN)."""
    m = re.fullmatch(r"sqlglot__w(\d+)_(\d+)", iid)
    if m:
        return ["--window", m.group(1), m.group(2)]
    m = re.fullmatch(r"sqlglot__pr(\d+)", iid)
    if not m:
        raise Infra(f"unsupported instance id {iid}")
    return ["--pr", m.group(1)]


def ensure_task(iid: str, state: dict, manifest: dict, log_dir: Path) -> dict:
    """Base image and task image for one task, built at most once per shard and verified by content."""
    if iid in state["tasks"] and "error" not in state["tasks"][iid]:
        info = state["tasks"][iid]
        if image_id(info["image"]) != info["image_id"]:
            raise Infra(f"task image {info['image']} changed or disappeared during the shard")
        return info
    task = json.loads((ROOT / "tasks" / "instances" / f"{iid}.json").read_text())
    base, image = task["base_image"], task["image_name"]
    info = {"image": image, "base_image": base, "base_commit": task["base_commit"], "disk_free_gb_before": disk_free_gb()}
    state["tasks"][iid] = info
    exp_file = manifest["protocol"]["expected_image_freeze"].get(base)
    expected = sorted({l.strip() for l in (ROOT / exp_file).read_text().splitlines() if "==" in l}) if exp_file else None
    t = time.time()
    if base in state["bases"] and image_id(base) == state["bases"][base]["image_id"]:
        info["base_reused"] = "built earlier in this shard"
    elif image_id(base) and expected and base_freeze(base) == expected:
        info["base_reused"] = "already on the runner with the expected dependency set"
    else:
        info["base_reused"] = False
        rc, _ = run(["bash", "scripts/build_base.sh"] + (["legacy"] if base.endswith("-legacy") else []), log_dir / "build_base.log", echo=False)
        if rc != 0:
            info["error"] = "base image build failed"
            raise Infra(info["error"])
    freeze = base_freeze(base)
    info["base_seconds"] = round(time.time() - t, 1)
    info["base_freeze_sha256"] = hashlib.sha256("\n".join(freeze).encode()).hexdigest()
    info["base_freeze_matches_expected"] = (freeze == expected) if expected else None
    if expected and freeze != expected:
        info["error"] = f"dependency set of {base} differs from {exp_file}: {sorted(set(freeze) ^ set(expected))}"
        raise Infra(info["error"])
    state["bases"][base] = {"image_id": image_id(base), "freeze_sha256": info["base_freeze_sha256"]}
    t = time.time()
    rc, out = run([sys.executable, "tasks/build_task.py", "--repo-dir", ".cache/sqlglot", *build_selector(iid),
                   "--image-only"], log_dir / "build_task.log")
    info["task_image_seconds"] = round(time.time() - t, 1)
    built = next((json.loads(l) for l in out.splitlines() if l.startswith("{") and "image_id" in l), None)
    if rc != 0 or not built or not built.get("hidden_material_matches"):
        info["error"] = f"task image build or hidden-material check failed (rc={rc})"
        raise Infra(info["error"])
    info.update(image_id=image_id(image), leak_check=built.get("leak_check"), disk_free_gb_after=disk_free_gb())
    return info


def ensure_reference(iid: str, state: dict, shard_dir: Path) -> dict:
    """Reference patch must be resolved on this runner; done once per task and shared by all models."""
    info = state["tasks"][iid]
    if "reference" not in info:
        lim, out_dir = state["limits"], shard_dir / "reference_check" / iid
        t = time.time()
        rc, out = run([sys.executable, "eval/evaluate.py", "--instance-id", iid, "--reference", "--out-dir", str(out_dir),
                       "--workers", str(lim["eval_workers"]), "--cpus", lim["eval_cpus"], "--memory", lim["eval_memory"]],
                      shard_dir / "reference.log")
        for f in out_dir.glob("*.patch"):   # never ship the reference patch with the evidence
            f.unlink()
        score = read_json(out_dir / "score.json") or {}
        info["reference"] = {"resolved": bool(score.get("resolved")), "category": score.get("category"),
                             "seconds": round(time.time() - t, 1), "eval_seconds": score.get("duration_s")}
    if not info["reference"]["resolved"]:
        raise Infra(f"reference patch is not resolved on this runner ({info['reference']['category']})")
    return info["reference"]


# ------------------------------------------------------------------ slot
def find_slot(shard: int, index: int) -> tuple[dict | None, dict]:
    plan = read_json(PLAN / "assignment.json")
    sh = next(s for s in plan["shards"] if s["shard"] == shard)
    slot = next((s for s in sh["slots"] if s["slot"] == index), None)
    return slot, plan


def cmd_slot(a) -> int:
    slot, plan = find_slot(a.shard, a.index)
    if not slot or slot["action"] == "skip":
        set_output(active="false")
        print(f"slot {a.index}: " + ("no such slot in this shard" if not slot else f"skipped ({slot.get('skip_reason')})"))
        return 0
    key, iid, cond = slot["key"], slot["instance_id"], slot["condition"]
    set_output(active="true", key=key, artifact=f"bench-{a.run_id}-{a.tag}-{key}")
    manifest = load_manifest(plan["manifest"])
    s = manifest["settings"]
    log_dir = ROOT / "logs" / "actions" / a.run_id / key / a.tag
    log_dir.mkdir(parents=True, exist_ok=True)
    shard_dir = shard_log_dir(a.run_id, a.tag, a.shard)
    state = read_json(STATE) or {}
    round_id = f"{a.run_id}/{key}/{a.tag}"
    res = {"slot": a.index, "started": time.time(), "task_exit_code": None, "exit_reason": None, "infrastructure_failure": False,
           "phases": {}, "timed_out": False}
    proc_key = None
    try:
        if not state.get("env_ok"):
            raise Infra("shard environment preparation failed; nothing was run for this combination")
        left = docker_ids("minisweagent-", "sqlglot-bench-eval-", "rlenv-")
        res["containers_left_from_previous_slot"] = len(left)
        if left:
            run(["docker", "rm", "-f", *left], echo=False)
        t = time.time()
        first_for_task = iid not in state["tasks"]
        info = ensure_task(iid, state, manifest, shard_dir)
        res["task_image_id"] = info.get("image_id")
        if first_for_task:
            res["phases"]["image"] = {"start": t, "end": time.time(), "seconds": round(time.time() - t, 1)}
        t = time.time()
        first_ref = "reference" not in info
        ensure_reference(iid, state, shard_dir)
        if first_ref:
            res["phases"]["reference"] = {"start": t, "end": time.time(), "seconds": round(time.time() - t, 1)}
        write_json(STATE, state)
        lim, t = state["limits"], time.time()
        if slot["action"] == "grade_only":
            write_json(log_dir / "resume_source.json", {"source_tag": slot["source_tag"], "patch_sha256": hashlib.sha256(
                (PLAN / "resume" / f"{key}.patch").read_bytes()).hexdigest()})
            rc, _ = run([sys.executable, "eval/evaluate.py", "--instance-id", iid, "--patch-file", str(PLAN / "resume" / f"{key}.patch"),
                         "--out-dir", f"results/{round_id}/grade_only/{iid}", "--workers", str(lim["eval_workers"]),
                         "--cpus", lim["eval_cpus"], "--memory", lim["eval_memory"]], log_dir / "task.log")
        else:
            cmd = [".venv/bin/python", "bench/round.py", "--run-id", round_id, "--instances", iid,
                   "--condition", f"{cond}={slot['model']}", "--provider-budget", str(slot["budget"]),
                   "--agent-workers", "1", "--agent-cpus", lim["agent_cpus"], "--agent-memory", lim["agent_memory"],
                   "--eval-jobs", "1", "--eval-workers", str(lim["eval_workers"]), "--eval-cpus", lim["eval_cpus"],
                   "--eval-memory", lim["eval_memory"], "--step-limit", str(s["step_limit"]), "--wall-time", str(s["wall_time"])]
            env = clean_env(PYTHONUNBUFFERED="1")
            for extra in s.get("agent_extra_configs") or []:   # e.g. rlenv/harness_env.yaml: episodes go through SQLGlotEnv
                cmd += ["--extra-config", extra]
            if s.get("agent_extra_configs"):
                env["PYTHONPATH"] = str(ROOT) + os.pathsep + env.get("PYTHONPATH", "")
                env["RLENV_EPISODE_DIR"] = str(ROOT / "runs" / round_id / "rlenv_episodes")
            if slot["scripted_config"]:
                cmd += ["--scripted-config", slot["scripted_config"]]
            else:
                proc_key = KEY_ENV[slot["provider"]]
                env[proc_key] = os.environ.get(proc_key, "")   # exactly one provider key, only for this process
            with open(log_dir / "task.log", "w") as logf:
                p = subprocess.Popen(cmd, cwd=ROOT, env=env, stdout=logf, stderr=subprocess.STDOUT, start_new_session=True)
                try:
                    rc = p.wait(timeout=s["slot_timeout_seconds"])
                except subprocess.TimeoutExpired:
                    res["timed_out"] = True
                    os.killpg(p.pid, signal.SIGINT)      # lets round.py stop its agents and write its summary
                    try:
                        rc = p.wait(timeout=120)
                    except subprocess.TimeoutExpired:
                        os.killpg(p.pid, signal.SIGKILL)
                        rc = p.wait()
            print((log_dir / "task.log").read_text(errors="replace")[-4000:])
        res["task_exit_code"] = rc
        res["phases"]["task"] = {"start": t, "end": time.time(), "seconds": round(time.time() - t, 1)}
        if res["timed_out"]:
            raise Infra(f"slot exceeded {s['slot_timeout_seconds']} s and was stopped; evidence may be incomplete")
        if rc != 0:
            raise Infra({2: "run directory already existed", 3: "pre-check failed (see precheck.json)",
                         4: "model access check failed; no agent was started"}.get(rc, f"harness exit code {rc}"))
        res["exit_reason"] = "completed"
    except Infra as e:
        res.update(exit_reason=str(e), infrastructure_failure=True)
    except Exception as e:  # noqa: BLE001 - anything unexpected here is an infrastructure failure
        res.update(exit_reason=f"{type(e).__name__}: {str(e)[:300]}", infrastructure_failure=True)
    finally:
        left = docker_ids("minisweagent-", "sqlglot-bench-eval-", "rlenv-")
        res["containers_removed_after_slot"] = len(left)
        if left:
            run(["docker", "rm", "-f", *left], echo=False)
        if slot["last_for_task"] and not a.keep_images and iid in state.get("tasks", {}):
            run(["docker", "rmi", "-f", state["tasks"][iid].get("image", "")], echo=False)
            state["tasks"][iid]["image_removed"] = True
        # exact-value check for the keys this step holds (the generic pattern scan runs in `finalize`)
        secrets = [v for k in SECRET_ENV if len(v := os.environ.get(k, "")) >= 8]
        hit = False
        for d in (ROOT / "runs" / a.run_id / key, ROOT / "results" / a.run_id / key, ROOT / "logs/actions" / a.run_id / key,
                  ROOT / "dataset" / a.run_id / key):
            for f in (p for p in d.rglob("*") if p.is_file()) if d.exists() else []:
                text = f.read_text(errors="replace")
                hit |= any(sv in text for sv in secrets)
        res.update(exact_key_value_found=hit, ended=time.time(), disk_free_gb=disk_free_gb(),
                   api_key_given_to_harness=proc_key)
        state.setdefault("slots", {})[key] = {"start": res["started"], "end": res["ended"], "reason": res["exit_reason"]}
        write_json(STATE, state)
        write_json(log_dir / "slot_result.json", res)
    print(json.dumps({k: res[k] for k in ("slot", "exit_reason", "infrastructure_failure", "task_exit_code")}))
    return 1 if res["infrastructure_failure"] else 0


# ------------------------------------------------------------------ finalize one slot (always runs)
def cmd_finalize(a) -> int:
    slot, plan = find_slot(a.shard, a.index)
    key = slot["key"]
    log_dir = ROOT / "logs" / "actions" / a.run_id / key / a.tag
    log_dir.mkdir(parents=True, exist_ok=True)
    res = read_json(log_dir / "slot_result.json")
    killed = res is None
    res = res or {"exit_reason": "slot step was cancelled or killed before it could record its result; evidence may be incomplete",
                  "infrastructure_failure": True, "phases": {}}
    rel = [f"logs/actions/{a.run_id}/{key}", f"runs/{a.run_id}/{key}", f"results/{a.run_id}/{key}", f"dataset/{a.run_id}/{key}"]
    # Generic credential patterns: a match is replaced in place by a marker (kind, length and a hash prefix are
    # recorded, never the text) and the evidence is still uploaded. The first real run lost two finished runs
    # because a pattern match blocked the whole upload although the exact-value check of this job's keys was clean.
    # Only an exact match of a key held by the job (checked in `slot`) or a reference patch blocks the upload.
    hits, redactions = [], []
    for r in rel:
        for f in (p for p in (ROOT / r).rglob("*") if p.is_file()) if (ROOT / r).exists() else []:
            if f.name == "reference.patch":
                hits.append(str(f.relative_to(ROOT)))
                continue
            text = f.read_text(errors="replace")
            found = [m.group(0) for m in CREDENTIAL.finditer(text)]
            if found:
                for v in sorted(set(found)):
                    digest = hashlib.sha256(v.encode()).hexdigest()[:12]
                    redactions.append({"file": str(f.relative_to(ROOT)), "kind": re.split(r"[^A-Za-z-]", v)[0][:8],
                                       "length": len(v), "sha256_12": digest, "count": found.count(v)})
                    text = text.replace(v, f"[REDACTED-CREDENTIAL-PATTERN-{digest}]")
                f.write_text(text, newline="")
    meta = {**slot, **res, "run_id": a.run_id, "tag": a.tag, "shard": a.shard, "finalized_at": time.time(),
            "evidence_possibly_incomplete": killed or bool(res.get("timed_out")), "credential_scan_hits": hits,
            "credential_pattern_redactions": redactions,
            "code_sha": plan["code_sha"], "manifest_sha256": plan["manifest_sha256"], "grader_version": plan["grader_version"],
            "github": {k: os.getenv(k) for k in ("GITHUB_RUN_ID", "GITHUB_RUN_ATTEMPT", "GITHUB_JOB", "GITHUB_SHA", "RUNNER_NAME")}}
    write_json(log_dir / "job_meta.json", meta)
    ok = not hits and not res.get("exact_key_value_found")
    stage = ROOT / "stage" / key
    if stage.exists():
        shutil.rmtree(stage)
    if ok:
        for r in rel:
            if (ROOT / r).exists():
                shutil.copytree(ROOT / r, stage / r)
    else:
        print(f"CREDENTIAL-LIKE CONTENT; evidence of {key} will NOT be uploaded: {hits}")
    set_output(scan_ok="true" if ok else "false")
    print(json.dumps({k: meta.get(k) for k in ("key", "action", "exit_reason", "infrastructure_failure", "credential_pattern_redactions")}))
    return 0


def cmd_shard_finalize(a) -> int:
    log_dir = shard_log_dir(a.run_id, a.tag, a.shard)
    log_dir.mkdir(parents=True, exist_ok=True)
    state = read_json(STATE) or {}
    plan = read_json(PLAN / "assignment.json") or {}
    sh = next((s for s in plan.get("shards", []) if s["shard"] == a.shard), {})
    write_json(log_dir / "shard_meta.json", {
        "run_id": a.run_id, "tag": a.tag, "shard": a.shard, "tasks": [t["id"] for t in sh.get("tasks", [])],
        "started": state.get("started"), "ended": time.time(), "env_ok": state.get("env_ok"), "limits": state.get("limits"),
        "bases": state.get("bases"), "task_images": state.get("tasks"), "slots": state.get("slots"),
        "disk_free_gb_end": disk_free_gb(),
        "github": {k: os.getenv(k) for k in ("GITHUB_RUN_ID", "GITHUB_RUN_ATTEMPT", "GITHUB_SHA", "RUNNER_NAME")}})
    hits = [str(f) for f in log_dir.rglob("*") if f.is_file()
            and ((f.suffix == ".patch" and f.stat().st_size > 0) or CREDENTIAL.search(f.read_text(errors="replace")))]
    stage = ROOT / "stage" / "_shard"
    if stage.exists():
        shutil.rmtree(stage)
    if not hits:
        shutil.copytree(log_dir, stage / log_dir.relative_to(ROOT))
    set_output(scan_ok="false" if hits else "true")
    print(f"shard {a.shard}: scan hits {hits}")
    return 0


def cmd_merge(a) -> int:
    dst = Path(a.dst)
    dst.mkdir(parents=True, exist_ok=True)
    n = 0
    for art in sorted(Path(a.src).glob("*")) if Path(a.src).exists() else []:
        if art.is_dir():
            shutil.copytree(art, dst, dirs_exist_ok=True)
            n += 1
    print(f"merged {n} artifact directories from {a.src} into {dst}")
    return 0


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("plan", "model-check", "env", "slot", "finalize", "shard-finalize"):
        p = sub.add_parser(name)
        p.add_argument("--run-id", required=True)
        p.add_argument("--tag", required=True)
        if name in ("plan", "model-check"):
            p.add_argument("--manifest", required=True)
        if name == "plan":
            p.add_argument("--only", default="")
            p.add_argument("--shard-count", type=int, default=0)
            p.add_argument("--resume-root", default="")
        if name in ("env", "slot", "finalize", "shard-finalize"):
            p.add_argument("--shard", type=int, required=True)
        if name in ("slot", "finalize"):
            p.add_argument("--index", type=int, required=True)
        if name == "slot":
            p.add_argument("--keep-images", action="store_true")
    p = sub.add_parser("merge")
    p.add_argument("--src", required=True)
    p.add_argument("--dst", required=True)
    a = ap.parse_args()
    sys.exit({"plan": cmd_plan, "model-check": cmd_model_check, "env": cmd_env, "slot": cmd_slot, "finalize": cmd_finalize,
              "shard-finalize": cmd_shard_finalize, "merge": cmd_merge}[a.cmd](a))


if __name__ == "__main__":
    main()
