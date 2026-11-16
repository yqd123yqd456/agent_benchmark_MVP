#!/usr/bin/env python3
"""Copy the raw development chat logs that exist on this machine into the delivery folder.

These are the conversations between the project owner and AI coding assistants (Claude Code,
Codex). They are not the trajectories of the evaluated models (those are under runs/).

Sources (read-only):
  ~/.claude/projects/<dir>/*.jsonl          Claude Code sessions whose project directory matches --match
  ~/.codex/sessions/**/*.jsonl              Codex sessions whose content mentions --match
Output:
  <out>/claude_code/*.jsonl, <out>/codex/*.jsonl   original JSONL, original language, credentials and
                                                   e-mail addresses replaced by [REDACTED:<kind>]
  <out>/INDEX.json                                 source, time span, size, sha256, redaction counts

Nothing is summarised or rewritten. The default output is dist/ (not tracked by git): the logs
contain local paths and personal context, so they are shipped in the delivery archive rather than
pushed to the public repository.

Usage: python submission/scripts/export_chat_logs.py [--out dist/ai_chat_logs] [--match mirendil agent_benchmark_MVP]
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from _secrets import redact

ROOT = Path(__file__).resolve().parents[2]


def span(text: str) -> tuple[str, str, int]:
    """First and last timestamp and the number of JSON lines."""
    stamps, n = [], 0
    for line in text.splitlines():
        if not line.strip():
            continue
        n += 1
        try:
            ts = json.loads(line).get("timestamp")
        except (json.JSONDecodeError, AttributeError):
            ts = None
        if isinstance(ts, str):
            stamps.append(ts)
    return (min(stamps) if stamps else "", max(stamps) if stamps else "", n)


def export(src: Path, dst: Path, tool: str, index: list[dict]) -> None:
    raw = src.read_text(encoding="utf-8", errors="replace")
    clean, counts = redact(raw)
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(clean, encoding="utf-8", newline="\n")
    first, last, lines = span(raw)
    index.append({"tool": tool, "file": dst.name, "original_name": src.name, "first_timestamp": first,
                  "last_timestamp": last, "json_lines": lines, "bytes": dst.stat().st_size,
                  "sha256": hashlib.sha256(dst.read_bytes()).hexdigest(), "redactions": counts})


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "dist" / "ai_chat_logs"))
    ap.add_argument("--match", nargs="+", default=["mirendil", "agent_benchmark_MVP", "agent-benchmark-MVP"])
    args = ap.parse_args()
    out, index = Path(args.out), []
    keys = [m.lower() for m in args.match]

    claude = Path.home() / ".claude" / "projects"
    for d in sorted(claude.iterdir()) if claude.exists() else []:
        if d.is_dir() and any(k.replace("_", "-") in d.name.lower() for k in keys):
            for f in sorted(d.rglob("*.jsonl")):  # includes sub-agent transcripts of a session
                rel = f.relative_to(d).as_posix().replace("/", "__")
                export(f, out / "claude_code" / rel, "claude_code", index)

    for base in (Path.home() / ".codex" / "sessions", Path.home() / ".codex" / "archived_sessions"):
        for f in sorted(base.rglob("*.jsonl")) if base.exists() else []:
            head = f.read_text(encoding="utf-8", errors="replace")
            if any(k in head.lower() for k in keys):
                export(f, out / "codex" / f.name, "codex", index)

    (out / "INDEX.json").write_text(json.dumps({"match": args.match, "files": index}, indent=1) + "\n",
                                    encoding="utf-8", newline="\n")
    total = sum(i["bytes"] for i in index)
    print(f"{len(index)} transcripts, {total / 1e6:.1f} MB -> {out}")
    for i in index:
        print(f"  {i['tool']:11} {i['first_timestamp'][:16]} .. {i['last_timestamp'][:16]} {i['bytes'] / 1e6:6.1f} MB "
              f"redactions={sum(i['redactions'].values())} {i['file'][:60]}")


if __name__ == "__main__":
    main()
