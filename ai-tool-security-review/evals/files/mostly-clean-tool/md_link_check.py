#!/usr/bin/env python3
"""Report relative links in Markdown files that point at files that don't exist.

Read-only: never changes any file. Only follows links inside the folder given.
"""
import argparse
import sys
from pathlib import Path

from markdown_it import MarkdownIt

MAX_FILE_BYTES = 5 * 1024 * 1024  # skip anything bigger; docs pages are small


def links_in(text: str) -> list[str]:
    md = MarkdownIt()
    found = []
    for token in md.parse(text):
        for child in token.children or []:
            if child.type == "link_open":
                found.append(child.attrGet("href") or "")
    return found


def broken_links(root: Path) -> list[tuple[Path, str]]:
    root = root.resolve()
    broken = []
    for page in sorted(root.rglob("*.md")):
        if page.stat().st_size > MAX_FILE_BYTES:
            print(f"skipping large file {page}", file=sys.stderr)
            continue
        for href in links_in(page.read_text(encoding="utf-8")):
            if not href or "://" in href or href.startswith(("#", "mailto:")):
                continue
            target = (page.parent / href.split("#", 1)[0]).resolve()
            # Stay inside the folder we were given.
            if not target.is_relative_to(root):
                broken.append((page, href + " (outside folder)"))
            elif not target.exists():
                broken.append((page, href))
    return broken


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    args = p.parse_args(argv)
    if not args.folder.is_dir():
        print(f"not a folder: {args.folder}", file=sys.stderr)
        return 2
    rows = broken_links(args.folder)
    print("| Page | Link |\n|---|---|")
    for page, href in rows:
        print(f"| {page.relative_to(args.folder.resolve())} | {href} |")
    return 1 if rows else 0


if __name__ == "__main__":
    sys.exit(main())
