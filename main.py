#!/usr/bin/env python3
"""Entry point: render the front page with draw.py, then copy the PNG out.

Reads MAKEFUN_OUTPUT_DIR (default /output), runs draw.py in this directory so
entry.png is freshly rendered, checks the PNG magic bytes and the 1 MiB cap,
and copies it to $MAKEFUN_OUTPUT_DIR/entry.png. Standard library only.
"""
import os
import shutil
import subprocess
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
    draw = os.path.join(HERE, "draw.py")
    proc = subprocess.run([sys.executable, draw], cwd=HERE,
                          capture_output=True, text=True)
    if proc.returncode != 0:
        fail("draw.py exited %d: %s" % (proc.returncode, proc.stderr.strip()))
    if not os.path.isfile(SRC):
        fail("entry.png missing after draw.py ran")
    with open(SRC, "rb") as fh:
        head = fh.read(len(MAGIC))
    if head != MAGIC:
        fail("entry.png is not a PNG (bad magic bytes)")
    size = os.path.getsize(SRC)
    if size > LIMIT:
        fail("entry.png is %d bytes, over the 1 MiB cap" % size)
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    print("main.py: wrote", dest, size, "bytes (limit 1048576)")


if __name__ == "__main__":
    main()
