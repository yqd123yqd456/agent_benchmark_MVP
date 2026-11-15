#!/usr/bin/env python3
"""Sample host load and per-container CPU/memory every few seconds into a JSONL file.

Usage: python bench/monitor.py --out runs/<id>/monitor.jsonl [--interval 5]   (stop with SIGTERM)
"""
import argparse
import json
import os
import subprocess
import time
from pathlib import Path


def mem_available_mb() -> int | None:
    try:
        for line in open("/proc/meminfo"):
            if line.startswith("MemAvailable:"):
                return int(line.split()[1]) // 1024
    except OSError:
        return None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--interval", type=float, default=5.0)
    args = ap.parse_args()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    fmt = "{{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}"
    with open(args.out, "a") as f:
        while True:
            t = time.time()
            rows = []
            try:
                ps = subprocess.run(["docker", "ps", "--format", "{{.Names}}\t{{.Image}}"], capture_output=True,
                                    text=True, timeout=20).stdout
                images = dict(l.split("\t") for l in ps.splitlines() if "\t" in l)
                st = subprocess.run(["docker", "stats", "--no-stream", "--format", fmt], capture_output=True,
                                    text=True, timeout=30).stdout
                for l in st.splitlines():
                    name, cpu, mem = l.split("\t")
                    rows.append({"name": name, "image": images.get(name), "cpu_pct": cpu.rstrip("%"),
                                 "mem": mem.split(" / ")[0]})
            except Exception as e:
                rows = [{"error": f"{type(e).__name__}: {e}"}]
            f.write(json.dumps({"t": round(t, 1), "load1": os.getloadavg()[0], "mem_available_mb": mem_available_mb(),
                                "containers": rows}) + "\n")
            f.flush()
            time.sleep(max(0.0, args.interval - (time.time() - t)))


if __name__ == "__main__":
    main()
