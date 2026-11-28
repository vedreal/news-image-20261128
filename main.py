#!/usr/bin/env python3
"""Entry for make.fun bounty news-image-20261128.

Writes one image summing up the world news of Saturday 28 November 2026
to /output/entry.png. The image (entry.png, drawn by draw.py with PIL from
checked AP / Reuters / CNA / Taiwan CEC reports of the day) ships in this
repository, and this program copies it to the output directory byte for
byte, so both grading runs produce identical output with no network and no
third-party packages.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("missing entry.png next to main.py", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    with open(dst, "rb") as fh:
        magic = fh.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        print("output is not a PNG", file=sys.stderr)
        return 1
    print("wrote", dst, os.path.getsize(dst), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
