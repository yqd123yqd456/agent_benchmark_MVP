# AI use in this project

AI tools were used throughout. This page says where, what a human checked, and where the raw
conversations are.

## Two different kinds of AI records

| Kind | What it is | Where |
|---|---|---|
| Development chat logs | Conversations between the project owner and AI coding assistants that built the benchmark | `sqlglot_bench_ai_chat_logs.zip` (see below) |
| Model trajectories | What the evaluated models did on benchmark tasks under mini-swe-agent | `runs/**/**.traj.json` in the evidence archive |

Neither replaces the other. The trajectories are benchmark data, not a description of how the
benchmark was made.

## What AI did

| Area | AI role | Human role |
|---|---|---|
| Research and plan (`research/`) | Claude searched and summarised prior work and proposed the design | Owner chose sqlglot, the harness and the models |
| Code (`eval/`, `bench/`, `tasks/`, `scripts/`, workflow) | Written by Claude Code and Codex | Owner reviewed behaviour through reports and results; no line-by-line code review |
| Task mining and builds | AI ran the candidate filters and builds | Owner set tiers, counts and stop points |
| Prompts | 5 early prompts hand-written with AI help from the hidden tests; later prompts drafted by AI from the PR, the patch and the tests; examples executed automatically | Round-5 prompts were **not** reviewed by a human; earlier ones were reviewed in part |
| Grader audit (`docs/grading_review.md`, `docs/r4_composite_audit.md`) | AI built wrong variants, found a false accept and fixed it | Owner read the audit and decided what to change |
| Model runs | AI launched and monitored runs within budgets approved by the owner | Owner approved models, budgets and reruns |
| Failure analysis (`docs/mini54_report.md`, `docs/r4_composite_results.md`) | AI read test output and patches and assigned causes | Not independently verified by a human |
| Submission audit (`submission/`) | Claude Code wrote the manifest, result and check scripts, the report and this page | Owner decides the final task set and submits |

## Raw chat logs

`submission/scripts/export_chat_logs.py` copies the transcripts that exist on the owner's machine,
in their original language (mostly Chinese) and original JSONL form. Only credentials and e-mail
addresses are replaced by `[REDACTED:<kind>]`; nothing is summarised. The archive holds an
`INDEX.json` with the time span, size, checksum and redaction counts of every file.

Exported on 2026-11-16: 3 Claude Code sessions and 35 Codex sessions, 70 MB before compression.
The Codex search matched every session that mentions this project's folder name, so sessions from
2026-11-06 to 2026-11-14 may include unrelated work and should be reviewed by the owner before
sharing.

The archive is not committed to the public repository because the logs contain local paths and
personal context. It is shipped with the submission (Drive link in [../README.md](../README.md)).

## Not exported (the owner has to add these by hand)

| Source | Used for | How to export |
|---|---|---|
| Claude Code sessions that ran in the cloud or in Codespaces (commits authored `Claude <noreply@anthropic.com>` on branches `claude/*`) | Most task building, audits and Actions runs | In each Codespace or cloud session: copy `~/.claude/projects/*/*.jsonl`, or open the session at claude.ai/code and use its export/share function; then put the files under `claude_code/` and rerun the export script |
| Claude.ai or ChatGPT web conversations (initial research, the pasted findings in the project notes) | Planning | Account settings → export data, or share links to the specific conversations |
| Sessions on other machines | — | Same script on that machine |

Until these are added, the chat-log requirement is only partly met; see
[../ACCEPTANCE.md](../ACCEPTANCE.md).
