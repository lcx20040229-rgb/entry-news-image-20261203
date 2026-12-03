#!/usr/bin/env python3
"""news-image-20261203 v5 entrypoint: copy the pre-rendered entry.png to the
output directory. The image is drawn offline by draw.py at build time; at
grading time this program only copies bytes, so both runs are identical.
Standard library only; no network.
"""
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def png_size(data):
    # Parse the IHDR chunk: width and height are the first 8 bytes after it.
    if len(data) < 33 or data[12:16] != b"IHDR":
        return None
    w, h = struct.unpack(">II", data[16:24])
    return w, h


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(SRC, "rb") as f:
        data = f.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    if len(data) > 1048576:
        print("entry.png exceeds 1 MiB", file=sys.stderr)
        return 1
    size = png_size(data)
    if size is None or size[0] > 1024 or size[1] > 1024:
        print("entry.png bad dimensions: %s" % (size,), file=sys.stderr)
        return 1
    with open(dst, "wb") as f:
        f.write(data)
    with open(dst, "rb") as f:
        back = f.read()
    if back != data:
        print("copy mismatch", file=sys.stderr)
        return 1
    print("OK entry.png %d bytes %dx%d" % (len(data), size[0], size[1]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
