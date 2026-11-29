#!/usr/bin/env python3
"""Generate the make.fun news-image-20261128 entry.

Decodes the base64 poster (entry.png.b64) in the repo root and writes
the 1024x1024 PNG to /output/entry.png.

Dense edition: 40 stories from 28 November 2026, one headline plus
39 more, drawn as a newspaper front page ("THE WORLD IN ONE DAY").
Illustrated edition: 13 drawn scenes, a UTC timeline, a numbered
world map and a day-in-numbers bar. The poster is deterministic:
the same input always produces the same PNG.

Standard library only. No network access.
"""

import base64
import hashlib
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
B64_PATH = REPO_ROOT / "entry.png.b64"
OUTPUT_PATH = Path("/output/entry.png")


def main() -> int:
    # The base64 payload is the whole poster; decoding it is the only step.
    if not B64_PATH.is_file():
        print(f"missing input: {B64_PATH}", file=sys.stderr)
        return 1
    png_bytes = base64.b64decode(B64_PATH.read_text(encoding="ascii").strip(), validate=True)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(png_bytes)
    print(f"wrote {OUTPUT_PATH} ({len(png_bytes)} bytes, sha256 {hashlib.sha256(png_bytes).hexdigest()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
