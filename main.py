#!/usr/bin/env python3
"""Generate the make.fun news-image-20261128 entry.

Reads the base64-encoded poster (entry.png.b64, stored in the repo root),
decodes it, and writes the 1024x1024 PNG to /output/entry.png.

Dense edition: the poster carries 40 stories from 28 November 2026 —
one headline story plus 39 more in a two-column grid.

Standard library only. No network access.
"""

import base64
import hashlib
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent
B64_PATH = REPO_ROOT / "entry.png.b64"
OUTPUT_DIR = Path("/output")
OUTPUT_PATH = OUTPUT_DIR / "entry.png"


def decode_poster(b64_path: Path) -> bytes:
    """Decode the base64 poster file and return the PNG bytes."""
    text = b64_path.read_text(encoding="ascii").strip()
    return base64.b64decode(text, validate=True)


def write_output(png_bytes: bytes, output_path: Path) -> None:
    """Write the PNG bytes to the output path, creating dirs as needed."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(png_bytes)


def main() -> int:
    if not B64_PATH.is_file():
        print(f"missing input: {B64_PATH}", file=sys.stderr)
        return 1
    png_bytes = decode_poster(B64_PATH)
    write_output(png_bytes, OUTPUT_PATH)
    digest = hashlib.sha256(png_bytes).hexdigest()
    print(f"wrote {OUTPUT_PATH} ({len(png_bytes)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
