"""Sanity checks for the profile page, run in CI.

- every SVG in assets/ parses as XML and contains no script, event handler,
  external reference or foreign object (GitHub would strip or block them);
- every local image the README points at exists.
"""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BANNED = re.compile(r"<script|<foreignObject|\son[a-z]+=|href=\"(?:https?:)?//|@import|url\((?!#)", re.I)


def main() -> int:
    problems: list[str] = []
    svgs = sorted((ROOT / "assets").glob("*.svg"))
    if not svgs:
        problems.append("assets/ has no SVG files")
    for path in svgs:
        text = path.read_text(encoding="utf-8")
        try:
            ET.fromstring(text)
        except ET.ParseError as exc:
            problems.append(f"{path.name}: not well-formed XML ({exc})")
        match = BANNED.search(text)
        if match:
            problems.append(f"{path.name}: contains {match.group(0)!r}")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for src in re.findall(r'<img[^>]*\ssrc="([^"]+)"', readme):
        if "://" not in src and not (ROOT / src).is_file():
            problems.append(f"README.md: image {src} does not exist")
    for line in problems:
        print(line)
    if problems:
        return 1
    print(f"{len(svgs)} figures OK, README images resolve")
    return 0


if __name__ == "__main__":
    sys.exit(main())
