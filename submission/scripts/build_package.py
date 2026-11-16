#!/usr/bin/env python3
"""Build the delivery archives under dist/ (not tracked by git).

  sqlglot_bench_main.zip      everything needed to rebuild the environments, run the agent, grade and
                              reproduce the tables: code, environment files, task material (prompts,
                              instances, hidden tests, reference patches), manifest, result tables, report
  sqlglot_bench_evidence.zip  raw evidence indexed by submission/results/evidence_manifest.json:
                              trajectories, patches, per-test results, logs, task validation runs
  sqlglot_bench_ai_chat_logs.zip  development chat logs exported by export_chat_logs.py (if present)

Each archive contains FILES.sha256 (one line per file). dist/PACKAGES.json records the size and
sha256 of every archive. Not packed: .git, virtual environments, caches, image tarballs.

Usage: python submission/scripts/build_package.py
"""
from __future__ import annotations

import hashlib
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DIST = ROOT / "dist"
SKIP_PARTS = {".git", ".venv", "__pycache__", ".cache", ".build", "dist", "handoff", "node_modules"}
SKIP_SUFFIXES = {".pyc", ".tar.gz", ".bundle"}
MAIN = ["README.md", "requirements-host.txt", "requirements-host.lock.txt", ".gitattributes", ".gitignore", ".github",
        "submission", "environment", "eval", "bench", "scripts", "tasks", "dataset/smoke", "docs", "research"]
EVIDENCE = ["runs", "results", "logs", "validation", "dataset"]


def files_under(rel: str, validation_of_hidden: bool | None = None):
    p = ROOT / rel
    it = [p] if p.is_file() else sorted(f for f in p.rglob("*") if f.is_file()) if p.is_dir() else []
    for f in it:
        parts = f.relative_to(ROOT).parts
        if SKIP_PARTS & set(parts) or any(f.name.endswith(s) for s in SKIP_SUFFIXES):
            continue
        if validation_of_hidden is not None and (len(parts) > 2 and parts[2] == "validation") != validation_of_hidden:
            continue
        yield f


def pack(name: str, files: list[Path]) -> dict:
    DIST.mkdir(exist_ok=True)
    out = DIST / name
    lines, raw = [], 0
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for f in files:
            arc = f.relative_to(ROOT).as_posix() if ROOT in f.parents else f.name
            if DIST in f.parents:
                arc = f.relative_to(DIST).as_posix()
            z.write(f, arc)
            lines.append(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {arc}")
            raw += f.stat().st_size
        z.writestr("FILES.sha256", "\n".join(lines) + "\n")
    info = {"archive": name, "files": len(files), "bytes": out.stat().st_size, "uncompressed_bytes": raw,
            "sha256": hashlib.sha256(out.read_bytes()).hexdigest()}
    print(f"{name}: {len(files)} files, {info['bytes'] / 1e6:.1f} MB (from {raw / 1e6:.1f} MB)")
    return info


def main() -> None:
    main_files = [f for rel in MAIN for f in files_under(rel)] + list(files_under("hidden", validation_of_hidden=False))
    evidence = [f for rel in EVIDENCE for f in files_under(rel)] + list(files_under("hidden", validation_of_hidden=True))
    packages = [pack("sqlglot_bench_main.zip", main_files), pack("sqlglot_bench_evidence.zip", evidence)]
    chat = DIST / "ai_chat_logs"
    if chat.is_dir():
        packages.append(pack("sqlglot_bench_ai_chat_logs.zip", sorted(f for f in chat.rglob("*") if f.is_file())))
    else:
        print("ai_chat_logs not exported yet: run submission/scripts/export_chat_logs.py")
    over = [p["archive"] for p in packages if p["bytes"] > 10_000_000]
    (DIST / "PACKAGES.json").write_text(json.dumps({"packages": packages, "over_10_MB": over}, indent=1) + "\n")
    if over:
        print("larger than 10 MB (share through a Drive link, see submission/README.md):", ", ".join(over))


if __name__ == "__main__":
    main()
