#!/usr/bin/env python3
"""Decode entry.png.b64 and write entry.png to the output directory.

Standard library only. No network access. Deterministic: the same input
always produces the same output bytes.
"""

import base64
import binascii
import os
import struct
import sys
from pathlib import Path


def png_dimensions(png_bytes):
    """Read width and height from the PNG IHDR chunk."""
    if len(png_bytes) < 33 or png_bytes[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    length, chunk_type = struct.unpack(">I4s", png_bytes[8:16])
    if chunk_type != b"IHDR" or length != 13:
        raise ValueError("missing or malformed IHDR chunk")
    width, height = struct.unpack(">II", png_bytes[16:24])
    return width, height


def main():
    here = Path(__file__).resolve().parent
    b64_path = here / "entry.png.b64"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_path = output_dir / "entry.png"

    try:
        b64_text = b64_path.read_text(encoding="ascii")
    except OSError as exc:
        print(f"error: cannot read {b64_path}: {exc}", file=sys.stderr)
        return 1

    try:
        png_bytes = base64.b64decode("".join(b64_text.split()), validate=True)
    except (binascii.Error, ValueError) as exc:
        print(f"error: entry.png.b64 is not valid base64: {exc}", file=sys.stderr)
        return 1

    if not png_bytes:
        print("error: decoded PNG is empty", file=sys.stderr)
        return 1

    try:
        width, height = png_dimensions(png_bytes)
    except ValueError as exc:
        print(f"error: decoded data is not a valid PNG: {exc}", file=sys.stderr)
        return 1

    print(f"decoded {len(png_bytes)} bytes, {width}x{height} px")
    if len(png_bytes) > 1024 * 1024:
        print("warning: image is over 1 MiB", file=sys.stderr)
    if width > 1024 or height > 1024:
        print("warning: image is larger than 1024x1024", file=sys.stderr)

    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        output_path.write_bytes(png_bytes)
    except OSError as exc:
        print(f"error: cannot write {output_path}: {exc}", file=sys.stderr)
        return 1

    try:
        written = output_path.read_bytes()
    except OSError as exc:
        print(f"error: cannot read back {output_path}: {exc}", file=sys.stderr)
        return 1
    if written != png_bytes:
        print("error: written file differs from decoded bytes", file=sys.stderr)
        return 1

    print(f"verified: {output_path} is byte-identical ({len(written)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
