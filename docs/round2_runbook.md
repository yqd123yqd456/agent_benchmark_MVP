# Round 2 runbook: two real models × two development tasks

Scope: `openai/gpt-6-luna` and `anthropic/claude-haiku-5-5`, each once on `sqlglot__pr9088` and
`sqlglot__pr8007` (4 agent runs). Both tasks are development tasks and are excluded from the
final 100-task set. This round does not start the 100-task benchmark.

**Status: real-model pilot completed in the user's Codespace on 2026-11-15. All four runs resolved.**
Run `r2_codespace_20261115_222042` took 846 seconds and reported USD 0.034193 in API cost.
See [the Codespace validation report](round2_codespace_validation.md) for raw evidence and limitations.
The launcher accepts `CLAUDE_API_KEY` as a fallback for `ANTHROPIC_API_KEY`.
Both model checks must pass before any agents launch.

## What one command does

`scripts/round2_start.sh` (about 3 minutes before agents start, on a prepared machine):

1. Prints machine, git and Docker facts; checks key presence only; stops if a key is missing.
2. Creates `.venv` and installs `requirements-host.txt` (mini-swe-agent 2.4.6, litellm 1.109.1).
3. Builds missing base/task images; `--image-only` verifies that the committed hidden material
   is byte-identical to what the clone produces and never rewrites it.
4. Grades the two reference patches on this machine; stops unless both are `resolved`.
5. Starts `bench/round.py` detached (`setsid nohup`), which then:
   - records `precheck.json` (including whether the *orchestrator process* sees the keys);
   - sends two minimal requests per model (plain + bash tool) and records their cost; a model
     that fails is not launched and is **not** replaced by another model;
   - starts both model processes within the same second, each with 2 workers → 4 task containers;
   - grades finished runs one at a time with one pytest worker;
   - retries infrastructure errors only, at most twice, each in a new `attemptN` directory;
   - writes `status.json` continuously and `summary.json`, `report.md`, `DONE` at the end.

## Settings and what they control

| Setting | Value | Enforced by |
|---|---|---|
| Model calls per task | 40 | `agent.step_limit` (checked before each call) |
| Agent wall time | 900 s | `agent.wall_time_limit_seconds` (checked before each call; a call or command in flight is not interrupted) |
| Command timeout | 180 s | `environment.timeout` (the agent continues after a timeout) |
| Agent container | 1 CPU, 3 GB, no network | `docker run --cpus 1 --memory 3g --network none` |
| Agent concurrency | 2 per model, 4 total | `-w 2` × 2 processes; verified from start/end times and from the monitor |
| Grading | 1 at a time, 1 pytest worker, 900 s timeout | single grading loop in `bench/round.py` |
| Budget per provider | 1.50 USD including access checks and retries | see below |

Budget mechanics (verified in the mini-swe-agent 2.4.6 source):

- `MSWEA_GLOBAL_COST_LIMIT` is per **process** (per batch). It is set to the provider's remaining
  budget when a batch starts. When exceeded, the current task ends with a `RuntimeError`, which
  this benchmark records as `budget_exceeded` (not a model failure, not retried).
- `agent.cost_limit` is per **task**: 95 % of the remaining budget divided by the number of tasks
  in the batch (about 0.71 USD here).
- Both are checked before a request is sent, so the final request can overshoot by its own cost.
- Costs come from litellm's price table; a model missing from it fails the access check.

With 4 containers capped at 1 CPU each on a 4-CPU machine, grading that overlaps with agents
competes for CPU; measured single-worker grading time is 87–130 s per patch under load.

## Commands (PowerShell on the local machine)

```powershell
$CS = "expert-chainsaw-wvwjv96x4q5hr75"
```
Update the Codespace checkout (stops if there are conflicting local changes; nothing is discarded):
```powershell
gh codespace ssh -c $CS -- -4 "cd /workspaces/agent_benchmark_MVP && git status --short --branch && git pull --ff-only origin claude/amazing-hawking-eppntg"
```
Start the round (login shell so that Codespaces secrets are loaded):
```powershell
gh codespace ssh -c $CS -- -4 "bash -lc 'cd /workspaces/agent_benchmark_MVP && scripts/round2_start.sh'"
```
Watch:
```powershell
gh codespace ssh -c $CS -- -4 "cd /workspaces/agent_benchmark_MVP && .venv/bin/python bench/status.py"
```
```powershell
gh codespace ssh -c $CS -- -4 "cd /workspaces/agent_benchmark_MVP && tail -n 20 logs/rounds/`$(cat logs/rounds/LATEST)/orchestrator.log"
```
When `[DONE]` appears in the status line, read the report:
```powershell
gh codespace ssh -c $CS -- -4 "cd /workspaces/agent_benchmark_MVP && cat runs/`$(cat logs/rounds/LATEST)/report.md"
```
Commit and push the raw outputs (trajectories, logs, patches, scores) after a credential scan:
```powershell
gh codespace ssh -c $CS -- -4 "cd /workspaces/agent_benchmark_MVP && scripts/round_commit.sh"
```
Copy to the local archive folder (run inside a local clone of the repository):
```powershell
git pull origin claude/amazing-hawking-eppntg
```
```powershell
$RUN = (Get-Content logs\rounds\LATEST).Trim(); $DST = "C:\Users\Yangq\OneDrive\Documents\Interview Prep\mirendil_take_home\round2_$RUN"; New-Item -ItemType Directory -Force $DST | Out-Null; Copy-Item -Recurse runs\$RUN, results\$RUN, logs\rounds\$RUN, docs\round2_runbook.md, bench\configs\sqlglot.yaml $DST
```
The actual Windows connection used `gh codespace ssh ... -- -4` successfully. Remote Git HTTPS
authentication was unavailable, so code was synchronized through a local Git bundle instead of
the `git pull` shown above. File transfer worked with `gh codespace cp --expand -- -4`.

## Where things are saved

```
runs/<run-id>/precheck.json, model_check_<name>.json, commands.txt, monitor.jsonl, status.json,
              summary.json, report.md, DONE
runs/<run-id>/<name>/attemptN/   preds.json, minisweagent.log, agent.stdout.log, round_overrides.yaml,
                                 <task>/<task>.traj.json (final), <task>.live.traj.json, started.json
results/<run-id>/<name>/attemptN/<task>/  submitted.patch, applied.patch, score.json, test_results.json, raw/
logs/rounds/<run-id>/            start.log, orchestrator.log, reference_check/
```
Trajectories can be browsed with `.venv/bin/mini-extra inspector runs/<run-id>`.

## Tested before hand-over (cloud container, 4 vCPU; scripted agents, not models)

Evidence: `validation/cloud/round_orchestrator_selftest/`.

| Test | Result |
|---|---|
| 2 scripted conditions × 2 tasks, 2 workers each | 4 concurrent agents measured from start/end times and by the monitor; container CPU capped at about 100 % |
| Same with a scripted fix, single-worker grading | 4 gradings in sequence, 87–130 s each; `resolved` / `functional_fail` as expected |
| Scripted agent that crashes | recorded as `infra_error`, retried twice in `attempt2`, `attempt3`, then reported separately |
| Start script without keys | stops before doing anything |
| Start script with deliberately invalid keys | both providers return an authentication error; no condition is launched; no model substituted; cost 0 |

The subsequent real-model pilot verified the Codespace, login-shell secrets, both exact model IDs,
and all four real submissions and fresh-container scores. Earlier scripted tests remain separate
evidence for failure and retry handling; those failure paths were not triggered by this real pilot.
