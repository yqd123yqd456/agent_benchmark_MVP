#!/usr/bin/env python3
"""Minimal access check for one model: a plain request and a bash-tool request via litellm.

Prints and stores a JSON record (ok, error, usage, cost in USD). Never prints API keys.
Usage: python bench/check_model.py --model openai/gpt-6-luna --out runs/<id>/model_check_luna.json
"""
import argparse
import json
import os
import time
from pathlib import Path

import litellm
from minisweagent.models.utils.actions_toolcall import BASH_TOOL

KEY_ENV = {"anthropic": "ANTHROPIC_API_KEY", "openai": "OPENAI_API_KEY", "gemini": "GEMINI_API_KEY",
           "openrouter": "OPENROUTER_API_KEY", "deepseek": "DEEPSEEK_API_KEY"}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    provider = args.model.split("/", 1)[0]
    key_env = KEY_ENV.get(provider)
    rec = {"model": args.model, "key_env": key_env, "key_present": bool(key_env and os.getenv(key_env)),
           "litellm_version": getattr(litellm, "__version__", None) or __import__("importlib.metadata").metadata.version("litellm"),
           "checks": [], "ok": False, "total_cost_usd": 0.0}
    tests = [("plain", {"messages": [{"role": "user", "content": "Reply with the single word OK."}]}),
             ("bash_tool", {"messages": [{"role": "user", "content": "Use the bash tool to run: echo hi"}],
                            "tools": [BASH_TOOL]})]
    for name, kwargs in tests:
        c = {"check": name, "ok": False}
        t0 = time.time()
        try:
            # Same call path and parameter handling as mini-swe-agent's LitellmModel (drop_params=True).
            r = litellm.completion(model=args.model, drop_params=True, max_tokens=256, **kwargs)
            msg = r.choices[0].message
            c.update(ok=True, served_model=getattr(r, "model", None), finish_reason=r.choices[0].finish_reason,
                     content=(msg.content or "")[:80], n_tool_calls=len(msg.tool_calls or []),
                     usage={k: getattr(r.usage, k, None) for k in ("prompt_tokens", "completion_tokens", "total_tokens")})
            try:
                c["cost_usd"] = float(litellm.cost_calculator.completion_cost(r, model=args.model))
            except Exception as e:  # price missing from the litellm registry
                c["cost_usd"] = None
                c["cost_error"] = f"{type(e).__name__}: {str(e)[:200]}"
        except Exception as e:
            c.update(error_type=type(e).__name__, error=str(e)[:600])
        c["seconds"] = round(time.time() - t0, 2)
        rec["checks"].append(c)
        rec["total_cost_usd"] += c.get("cost_usd") or 0.0
    rec["ok"] = all(c["ok"] for c in rec["checks"]) and all(c.get("cost_usd") for c in rec["checks"])
    rec["tool_calling_ok"] = any(c["check"] == "bash_tool" and c.get("n_tool_calls") for c in rec["checks"])
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(rec, indent=2))
    print(json.dumps(rec))


if __name__ == "__main__":
    main()
