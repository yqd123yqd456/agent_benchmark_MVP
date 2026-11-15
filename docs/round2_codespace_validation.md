# Codespaces real-model pilot, 2026-11-15

Run `r2_codespace_20261115_222042` completed all four real-model runs and fresh-container evaluations. Both Luna and Haiku resolved PR 9088 and PR 8007. All four patches passed their hidden F2P and P2P requirements. There were no infrastructure retries, API retry log entries, empty submissions, or budget stops in this run.

The orchestrator took 846 seconds (14 minutes 6 seconds), excluding first-time host installation, image construction, and reference checks. Total API cost reported by LiteLLM was **USD 0.034193**, including both model-access checks. This is an estimated API cost, not a reconciliation with provider billing.

| Model | PR | Calls | Agent seconds | Evaluation seconds | API cost, excluding access check | Result |
|---|---|---:|---:|---:|---:|---|
| Luna | 9088 | 11 | 38.2 | 221.3 | $0.003741 | resolved; F2P 2/2, no P2P failures |
| Luna | 8007 | 25 | 180.0 | 150.3 | $0.013027 | resolved; F2P 1/1, no P2P failures |
| Haiku | 9088 | 15 | 673.8 | 140.1 | $0.005581 | resolved; F2P 2/2, no P2P failures |
| Haiku | 8007 | 16 | 489.0 | 117.4 | $0.011758 | resolved; F2P 1/1, no P2P failures |

Agent time includes model calls and agent-issued shell commands, including tests. It is not model inference latency alone. The two development tasks cannot establish a model ranking or estimate the final benchmark resolve rate.

## Environment and execution

- Codespace: `expert-chainsaw-wvwjv96x4q5hr75`, hostname `codespaces-acf882`; 4 CPU, about 15.6 GiB RAM, x86_64, Docker 29.9.2-2.
- Source checkout before local launch fixes: `7433850c2cf7373f18f27ef069c77e09c0d66c10`, branch `claude/amazing-hawking-eppntg`.
- Host Python: 3.14.2. Tasks use the repository's digest-pinned Python 3.12 image and existing current/legacy dependency sets. Actual host packages are preserved in the round log directory.
- Both reference patches were re-evaluated successfully on this Codespace before any model task started. Task-image reconstruction verified hidden material matches the committed material, one Git commit in each image, and SQLGlot imported from `/testbed`.
- Both providers passed plain and bash-tool API checks. Returned model IDs were `gpt-6-luna` and `claude-haiku-5-5`.
- The existing secret was named `CLAUDE_API_KEY`. The launcher maps it to `ANTHROPIC_API_KEY` without printing it. `OPENAI_API_KEY` was already available.
- Two model processes each used two agent workers; the maximum overlap was four from both task intervals and container samples. Each agent container had a 1 CPU / 3 GiB cap and no network. Evaluation was serialized with one pytest worker.
- Per-task limits were 40 model calls and a 900-second agent time limit. Per-provider soft budget was USD 1.50, including access checks and retries. Limits are checked before calls and can overshoot on an in-flight call.

Windows SSH required `-4`. The remote checkout could not authenticate `git fetch` over HTTPS, so the authenticated local clone supplied a Git bundle through `gh codespace cp --expand -- -4`; no GitHub token was forwarded. A queue waited for both reference validations before launching the orchestrator. Exact preparation and launch scripts are archived locally under `mirendil_take_home/sources/`.

## Launch fixes and observations

The launcher now accepts `CLAUDE_API_KEY` as a fallback. The orchestrator also stops before launching any agent if either provider fails its access check. A mixed-access check verified zero launches when one provider passes and the other fails. These fixes are preserved in `logs/rounds/r2_codespace_20261115_222042/launch_fixes.patch`.

Three observations should inform the next pilot:

1. The grader excludes optional `tests/test_sqlglotc.py`, while an agent's plain full-suite command can encounter its collection error. Future task instructions should state the supported test command consistently for every model. Do not retrospectively change this run's prompts or results.
2. `status.json` refreshes pause during synchronous grading. Per-step trajectory files keep updating and were read directly during this run. A future status-reader improvement can merge live trajectory data while the coordinator grades.
3. One pytest worker does not impose a one-core cap on the grading container or native libraries. The recorded 392.16% maximum container CPU includes grading containers; it is not evidence that an agent escaped its CPU limit. The first evaluation took 221.3 seconds under overlap, versus 139.7 seconds for its earlier reference check. Test duration, model-issued testing, and grader CPU usage need separate accounting before increasing concurrency.

The monitor collected 166 samples, observed four agent containers, and recorded minimum host available memory of 8310 MB. Final container inspection found no remaining task or grading containers.

## Evidence and next step

- [Generated report](../runs/r2_codespace_20261115_222042/report.md)
- [Summary JSON](../runs/r2_codespace_20261115_222042/summary.json)
- [Credential scan](../runs/r2_codespace_20261115_222042/credential_scan.json)
- Raw trajectories and submissions: `runs/r2_codespace_20261115_222042/`.
- Applied patches, scores, and raw test outputs: `results/r2_codespace_20261115_222042/`.
- Commands, launch configuration, and host package versions: `logs/rounds/r2_codespace_20261115_222042/`.
- Codespace build and reference-check evidence: `logs/codespace_prep/`.

An exact-value scan against the configured API credentials passed before downloading the archive; credential values were never printed. The full archive is also kept in the local take-home folder.

The next useful experiment is a larger paired development sample with varied components and patch sizes, after making the supported test command explicit. Retain four-agent concurrency initially and one global grading slot, and measure grading CPU separately. The formal 100-task set and a third model have not been launched.
