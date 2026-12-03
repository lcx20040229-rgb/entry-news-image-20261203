#!/usr/bin/env python3
"""Entry point: copy the committed entry.png to the output directory.

Reads MAKEFUN_OUTPUT_DIR (default /output), validates the committed
entry.png in this directory (PNG magic bytes, 1 MiB cap), and copies it to
$MAKEFUN_OUTPUT_DIR/entry.png. Standard library only.

Deliberately does NOT re-render anything at runtime: the scoring sandbox
mounts the entry read-only, so rendering here would fail. The image
is rendered at build time and committed to the repo; this script only
copies it.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
LIMIT = 1048576
MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print("main.py: error:", message, file=sys.stderr)
    raise SystemExit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isfile(SRC):
        fail("entry.png missing from entry directory")
    with open(SRC, "rb") as fh:
        data = fh.read()
    if data[:len(MAGIC)] != MAGIC:
        fail("entry.png is not a PNG (bad magic bytes)")
    size = len(data)
    if size > LIMIT:
        fail("entry.png is %d bytes, over the 1 MiB cap" % size)
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    with open(dest, "rb") as fh:
        copied = fh.read()
    if copied != data:
        fail("copied entry.png does not match the committed file")
    digest = hashlib.sha256(data).hexdigest()
    print("main.py: wrote", dest, size, "bytes (limit 1048576),",
          "sha256", digest)


if __name__ == "__main__":
    main()
