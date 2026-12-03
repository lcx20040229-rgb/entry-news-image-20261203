#!/usr/bin/env python3
"""main.py — news-image-20261203 v4 entrypoint.

Copies the pre-rendered entry.png shipped in this repository to
$MAKEFUN_OUTPUT_DIR/entry.png and validates it. It never draws,
never writes to the repository directory, and never touches the
network: the grading sandbox mounts the repo read-only, so the
only writable path is the output directory.
"""
import hashlib
import os
import struct
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576
MAX_DIM = 1024


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as fh:
        data = fh.read()
    if data[:8] != PNG_MAGIC:
        print("error: entry.png is not a PNG", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print("error: entry.png exceeds 1 MiB", file=sys.stderr)
        return 1
    with open(dst, "wb") as fh:
        fh.write(data)
    # Round-trip check: what we wrote must be byte-identical, a whole
    # PNG, and within the 1024x1024 gate (IHDR is the first chunk).
    with open(dst, "rb") as fh:
        back = fh.read()
    if back != data:
        print("error: round-trip bytes differ", file=sys.stderr)
        return 1
    if len(back) < 33 or back[12:16] != b"IHDR":
        print("error: entry.png has no IHDR chunk", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", back[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        print("error: entry.png exceeds 1024x1024", file=sys.stderr)
        return 1
    print("copied %d bytes sha256=%s (%dx%d)" % (
        len(data), hashlib.sha256(data).hexdigest(), width, height))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
