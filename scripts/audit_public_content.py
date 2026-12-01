#!/usr/bin/env python3
"""Fail closed on known private artifact links and high-confidence credential patterns."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", "target", "dist", ".quartz", "content"}
SKIP_SUFFIXES = {".duckdb", ".gpickle", ".msgpack", ".pyc", ".log", ".zip"}
PATTERNS = {
    "private Claude artifact URL": re.compile(r"https?://claude\.ai/artifact/[A-Za-z0-9_-]+", re.I),
    "GitHub token": re.compile(r"(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})"),
    "AWS access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "private key header": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
}
TEXT_SUFFIXES = {".md", ".html", ".htm", ".py", ".sql", ".yaml", ".yml", ".json", ".jsonl", ".csv", ".toml", ".txt", ".svg", ".css", ".js", ".ts"}


def main() -> int:
    findings: list[str] = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in rel.parts) or path.suffix.lower() in SKIP_SUFFIXES:
            continue
        if path.name in {".DS_Store", "Thumbs.db"} or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for label, pattern in PATTERNS.items():
            if pattern.search(text):
                findings.append(f"{rel}: {label}")
    if findings:
        print("Public-content audit failed:")
        print("\n".join(sorted(set(findings))))
        return 1
    print("Public-content audit passed (known private artifact links and credential patterns not found).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
