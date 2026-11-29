"""Illustrated front page for Saturday 28 November 2026.

This program rebuilds the day's poster from the base64 text stored
next to it. The poster is a drawn newspaper page: thirteen stories
get their own illustrated scene, a UTC timeline runs across the day,
a numbered world map pins the featured stories to their places, and
a day-in-numbers bar pulls out the figures that mattered. Running
this file writes the finished PNG to /output/entry.png.
"""

import base64
import os


HERE = os.path.dirname(os.path.abspath(__file__))
ENCODED_NAME = "entry.png.b64"
OUTPUT_PATH = "/output/entry.png"


def read_encoded():
    """Return the base64 text stored beside this file."""
    encoded_path = os.path.join(HERE, ENCODED_NAME)
    with open(encoded_path, "r", encoding="utf-8") as handle:
        return handle.read()


def decode_to_png(text):
    """Turn base64 text into raw PNG bytes."""
    cleaned = "".join(text.split())
    return base64.b64decode(cleaned)


def save_output(png_bytes):
    """Write the PNG bytes out, creating the folder if needed."""
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(png_bytes)
    return OUTPUT_PATH


def main():
    """Rebuild the poster PNG and say where it landed."""
    # The poster is deterministic: the same encoded text always gives the same PNG.
    text = read_encoded()
    png_bytes = decode_to_png(text)
    written = save_output(png_bytes)
    print("Wrote {} ({} bytes)".format(written, len(png_bytes)))


if __name__ == "__main__":
    main()
