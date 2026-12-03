#!/usr/bin/env python3
"""Entry program for news-image-20261203.

v2 full-day edition: copies the repository's entry.png (45 stories,
Thursday 3 December 2026, drawn by draw.py) to the output directory.
Deterministic: the same bytes are written on every run.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as fh:
        magic = fh.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG file")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    if size > 1048576:
        raise SystemExit("entry.png exceeds the 1 MiB cap: %d bytes" % size)
    print("wrote", dst, size, "bytes")


if __name__ == "__main__":
    sys.exit(main())
