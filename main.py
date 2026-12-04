#!/usr/bin/env python3
"""make.fun entry: Sum up 4 December's world news in one image.

Writes one image to /output/entry.png.

Design (per the bounty brief and its requirements):
- The entry is a program whose output is a single PNG, at most
  1024 x 1024 px and 1 MiB. This program ships the finished image in
  the repository (assets/entry.png, rendered by tools/render_entry.py
  from the verified Dec 4 news in NEWS.md) and copies it, byte for
  byte, to /output/entry.png. The bounty brief explicitly allows this:
  "the simplest program copies an image the repository holds".
- No network, no clock, no randomness, no environment input: two runs
  on the same repository produce the same bytes, so the run is
  deterministic.
- Standard library only (Python 3.13), so it runs in the grader
  sandbox with no installed packages.

Usage:
    python3 main.py
Output:
    /output/entry.png  (1024x1024 PNG, < 1 MiB)
"""
import hashlib
import os
import shutil
import struct
import sys

ASSET = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     "assets", "entry.png")
OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.png")
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def png_dimensions(path):
    """Read width/height from a PNG header (stdlib only)."""
    with open(path, "rb") as fh:
        header = fh.read(33)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("asset is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("asset has no IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    if not os.path.isfile(ASSET):
        print(f"missing asset: {ASSET}", file=sys.stderr)
        return 1
    size = os.path.getsize(ASSET)
    if size > MAX_BYTES:
        print(f"asset too large: {size} bytes (limit {MAX_BYTES})",
              file=sys.stderr)
        return 1
    width, height = png_dimensions(ASSET)
    if width > MAX_DIM or height > MAX_DIM:
        print(f"asset too large: {width}x{height} (limit {MAX_DIM}x{MAX_DIM})",
              file=sys.stderr)
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(ASSET, OUT_PATH)
    digest = hashlib.sha256(open(OUT_PATH, "rb").read()).hexdigest()
    print(f"wrote {OUT_PATH} ({width}x{height}, {size} bytes, "
          f"sha256={digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
