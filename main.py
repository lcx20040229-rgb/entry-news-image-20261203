#!/usr/bin/env python3
"""news-image-20261203 v3 entrypoint.

Build-time rendering lives in draw.py (run locally, entry.png committed).
At grade time the sandbox is read-only, so this program only copies the
committed entry.png to $MAKEFUN_OUTPUT_DIR/entry.png and validates it.
Standard library only; no network; deterministic.
"""
import hashlib
import os
import shutil
import struct
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        sys.exit("entry.png is not a PNG")
    if len(data) > 1048576:
        sys.exit("entry.png exceeds 1 MiB")
    # IHDR: width/height are the first 8 bytes after the 8-byte signature
    # and the 8-byte chunk header; both must be at most 1024.
    width, height = struct.unpack(">II", data[16:24])
    if width > 1024 or height > 1024:
        sys.exit("entry.png exceeds 1024x1024")
    with open(dst, "wb") as f:
        f.write(data)
    print("copied entry.png", len(data), "bytes", "%dx%d" % (width, height),
          hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()
