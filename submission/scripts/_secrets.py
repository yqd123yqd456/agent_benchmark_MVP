"""Patterns for credentials. Shared by the package check and the chat-log export.

Matches are never printed: callers report the pattern name, the file and the line number only.
"""
from __future__ import annotations

import re

PATTERNS: dict[str, re.Pattern] = {
    # Keys are delimited tokens: the look-arounds keep "sk-" inside a long base64 blob from matching.
    "anthropic_key": re.compile(r"(?<![A-Za-z0-9_\-/+])sk-ant-[A-Za-z0-9_\-]{20,200}(?![A-Za-z0-9_\-/+=])"),
    "openai_key": re.compile(r"(?<![A-Za-z0-9_\-/+])sk-(?:proj-|svcacct-)?[A-Za-z0-9_\-]{32,200}(?![A-Za-z0-9_\-/+=])"),
    "github_token": re.compile(r"(?<![A-Za-z0-9_\-/+])(?:(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,80}|github_pat_[A-Za-z0-9_]{40,120})(?![A-Za-z0-9_\-/+=])"),
    "aws_access_key": re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b"),
    "google_api_key": re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b"),
    "slack_token": re.compile(r"\bxox[abprs]-[A-Za-z0-9\-]{10,}"),
    "private_key_block": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY-----"),
    "bearer_token": re.compile(r"(?i)authorization['\"]?\s*[:=]\s*['\"]?bearer\s+[A-Za-z0-9._\-]{20,}"),
    "key_assignment": re.compile(
        r"(?i)\b[A-Z0-9_]*(?:API_KEY|SECRET_KEY|ACCESS_TOKEN|AUTH_TOKEN|PASSWORD)\b['\"]?\s*[:=]\s*['\"]?"
        r"(?!\.\.\.|<|\$|\{|xxx|your|none|null|true|false|redacted|\*)[A-Za-z0-9+/_\-]{24,}"),
}
EMAIL = re.compile(r"\b[A-Za-z0-9._%+\-]+@(?!users\.noreply\.github\.com|anthropic\.com|example\.com)[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b")


def scan(text: str) -> list[tuple[str, int]]:
    """Return (pattern name, line number) for every credential-like match."""
    hits = []
    for name, pat in PATTERNS.items():
        for m in pat.finditer(text):
            hits.append((name, text.count("\n", 0, m.start()) + 1))
    return hits


def redact(text: str, emails: bool = True) -> tuple[str, dict[str, int]]:
    """Replace credential-like strings (and optionally e-mail addresses) by a marker; return counts."""
    counts: dict[str, int] = {}
    for name, pat in PATTERNS.items():
        text, n = pat.subn(f"[REDACTED:{name}]", text)
        if n:
            counts[name] = n
    if emails:
        text, n = EMAIL.subn("[REDACTED:email]", text)
        if n:
            counts["email"] = n
    return text, counts
