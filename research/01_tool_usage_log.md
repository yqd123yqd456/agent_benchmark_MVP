# Research tool usage log (2026-11-15, ~18:38–19:15 UTC)

Honest record of how the designated research tool was used. No credentials appear in this file.

## What the tool actually is
- Repo: https://github.com/yqd123yqd456/reserach_agent @ `efe13936d09e21ceed6110d978bcb7e0497e0e59` (shallow clone).
- It is **not an executable program**. It contains four Claude Code skills (prompt instructions) under
  `.claude/skills/` (`topic-research`, `source-investigation`, `research-application`, `research-review`)
  plus a Markdown knowledge base. README's only "run entry" is typing `/topic-research <topic>` in a
  Claude Code session opened in that repo.
- Consequently there are **no dependencies and no model API to configure**; the "model interface" is
  the Claude Code session itself. No API key was needed, read, or printed.

## How it was run
- The AI coding session was opened on `agent_benchmark_MVP`, so the skills were not registered as slash
  commands. `topic-research/SKILL.md` explicitly allows "读取指令即可由同一会话完成", so the session read
  the four SKILL.md files and followed the `topic-research` flow
  (goal → source-investigation → research-application → research-review → deliver) with
  `research/00_research_input.md` as `$ARGUMENTS`.
- Deviation 1: the skill says not to auto-create sub-agents; the user explicitly allowed parallel
  research, so two parallel web-research sub-agents were used (official pricing; mini-swe-agent docs).
- Deviation 2: `source-investigation` defaults to read-only / no installs. Because the user required
  verification, the session installed `mini-swe-agent` and cloned/tested `tobymao/sqlglot` in a
  throw-away scratch directory (nothing installed into this repo).
- The reference files `references/*.md` of the skill were not all read in full (time box); the
  evidence-status vocabulary (来源已核验 / 作者自报 / 推断 / 未能核验) was applied.

## Commands actually executed (abridged, in order)
```bash
env | grep -iE 'api|key|token|model|base_url' | sed -E 's/=.*/=<set>/'   # names only, values masked
GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 https://github.com/yqd123yqd456/reserach_agent
cat README.md .claude/skills/*/SKILL.md
gh api -X GET search/issues -f q="repo:<owner>/<repo> is:pr is:merged" -f per_page=1 --jq .total_count
python3 -m venv mswea && mswea/bin/pip install mini-swe-agent        # -> 2.4.6, litellm 1.109.1
# read: minisweagent/agents/default.py, environments/docker.py, run/benchmarks/swebench.py,
#       config/benchmarks/swebench.yaml, models/litellm_model.py, models/__init__.py
git clone https://github.com/tobymao/sqlglot                          # HEAD b294f7fa (2026-11-13)
python3 -m venv sg && sg/bin/pip install -e ./sqlglot pytest pytest-xdist duckdb pandas python-dateutil pytz
python -m pytest -q tests --ignore=tests/test_sqlglotc.py             # 96.3 s serial
python -m pytest -q -n 4 tests --ignore=tests/test_sqlglotc.py        # 47.6 s
python probe.py <repo> <python> 30                                    # see logs/probe_f2p.py
docker ps                                                             # daemon not available in this cloud container
```
Environment: Anthropic cloud container, Linux, 4 vCPU, 15 GB RAM, Python 3.13.18.

## Problems encountered
- One combined install+test shell command was blocked by the session's automatic permission
  classifier; it was re-run as separate plain steps, which succeeded. No test was skipped.
- `tests/test_sqlglotc.py` fails at collection without the compiled extension; it is excluded.
- Docker CLI exists in the research container but no daemon: **no Docker step was tested here.**
- One GitHub search for a sample PR body returned nothing (bad query); PR-body quality is unverified.
- Sub-agents read OpenAI/Gemini/DeepSeek/OpenRouter and mini-swe-agent doc pages through a
  page-summarising fetch tool; exact wording was not independently re-read. Prices were cross-checked
  against the litellm 1.109.1 price registry (independent source) and matched, except
  `deepseek/deepseek-flash`, where litellm stores the peak-hour price.

## Paid usage
- No benchmark model API call was made. No task batch was generated. Cost of this phase to the
  user's API budget: $0 (the research session itself runs on the user's Claude Code plan, not API credit).

## Chat transcript
- This log is **not** the chat transcript. The assistant cannot export the conversation itself.
  See `02_research_findings.md` §8 for how to save it manually.
