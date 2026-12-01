#!/usr/bin/env python3
"""Stage the existing Knowledge vault into Quartz's generated content directory."""

from __future__ import annotations

import shutil
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "content"
SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", "target", "dist", ".quartz"}
SKIP_SUFFIXES = {".duckdb", ".gpickle", ".msgpack", ".pyc", ".log", ".zip"}
SKIP_NAMES = {".DS_Store", "Thumbs.db"}
WIKILINK = re.compile(r"\[\[([^\]]+)\]\]")


def normalize_frontmatter(text: str) -> str:
    """Convert vault shorthand in YAML frontmatter to valid values for Quartz."""
    parts = text.split("---", 2)
    if len(parts) != 3 or parts[0].strip():
        return text
    front = parts[1]
    normalized = []
    for line in front.splitlines():
        if line.startswith("tags:") and line[5:].strip().startswith("["):
            raw = line[5:].strip()
            if raw.endswith("]"):
                values = [item.strip().strip("\"'") for item in raw[1:-1].split(",") if item.strip()]
                values = [item.removeprefix("#") for item in values]
                line = "tags: [" + ", ".join(json.dumps(item, ensure_ascii=False) for item in values) + "]"
        elif line.startswith("related:"):
            raw = line[len("related:"):].strip()
            values = WIKILINK.findall(raw)
            if values:
                line = "related: [" + ", ".join(json.dumps(value, ensure_ascii=False) for value in values) + "]"
        else:
            scalar = re.match(r"^([A-Za-z_][A-Za-z0-9_-]*):\s*(.*)$", line)
            if scalar:
                key, value = scalar.groups()
                value = value.strip()
                # Quote plain scalar values so colons, quotes, hashes and URLs in
                # source descriptions cannot make otherwise useful vault metadata invalid YAML.
                if value and not value.startswith(("[", "{", "|", ">", "&", "*", "!")):
                    if value[:1] in {"'", '\"'} and value[-1:] == value[:1]:
                        value = value[1:-1]
                    line = f"{key}: {json.dumps(value, ensure_ascii=False)}"
        normalized.append(line)
    return parts[0] + "---" + "\n".join(normalized) + "\n---" + parts[2]


def copy_tree(source: Path, destination: Path) -> int:
    copied = 0
    for path in source.rglob("*"):
        rel = path.relative_to(source)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        if path.is_dir():
            continue
        if path.name in SKIP_NAMES or path.name.startswith(".") or path.suffix.lower() in SKIP_SUFFIXES:
            continue
        target = destination / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        if path.suffix.lower() == ".md":
            target.write_text(normalize_frontmatter(path.read_text(encoding="utf-8")), encoding="utf-8")
        else:
            shutil.copy2(path, target)
        copied += 1
    return copied


def main() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    total = 0
    for folder in ("notes", "hubs", "assets", "examples"):
        src = ROOT / folder
        if src.exists():
            total += copy_tree(src, OUT / folder)
    for filename in ("glossary.md", "review.md"):
        src = ROOT / filename
        if src.exists():
            target = OUT / filename
            target.write_text(normalize_frontmatter(src.read_text(encoding="utf-8")), encoding="utf-8")
            total += 1
    # The vault's raw index is retained under a distinct name; the Portal is the site homepage.
    if (ROOT / "index.md").exists():
        shutil.copy2(ROOT / "index.md", OUT / "vault-index.md")
        total += 1
    portal = ROOT / "portal"
    total += copy_tree(portal, OUT / "portal")
    shutil.copy2(portal / "index.md", OUT / "index.md")
    print(f"Staged {total} public source files in {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
