#!/usr/bin/env python3
"""Check local Markdown and HTML links in the repository README."""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
MARKDOWN_LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
HTML_HREF = re.compile(r"""\bhref\s*=\s*["']([^"']+)["']""", re.IGNORECASE)


def local_target(raw: str) -> Path | None:
    raw = raw.strip().strip("<>")
    if not raw or raw.startswith("#"):
        return None
    parsed = urlsplit(raw)
    if parsed.scheme or parsed.netloc:
        return None
    path = unquote(parsed.path)
    if not path:
        return None
    target = ROOT / path.lstrip("/") if path.startswith("/") else README.parent / path
    return target.resolve()


def main() -> int:
    if not README.is_file():
        print("README.md not found", file=sys.stderr)
        return 2

    text = README.read_text(encoding="utf-8")
    links = MARKDOWN_LINK.findall(text) + HTML_HREF.findall(text)
    missing = []
    for raw in links:
        target = local_target(raw)
        if target is not None and not target.exists():
            missing.append((raw, target.relative_to(ROOT) if target.is_relative_to(ROOT) else target))

    if missing:
        for raw, target in missing:
            print(f"Broken local link: {raw} -> {target}", file=sys.stderr)
        return 1

    print(f"README link check passed ({len(links)} links scanned).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
