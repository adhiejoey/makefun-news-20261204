#!/usr/bin/env python3
"""Entry point for the make.fun news-image bounty (news-image-20261204).

Stdlib only. Copies the pre-rendered entry.png that ships beside this
script, byte for byte, to $MAKEFUN_OUTPUT_DIR/entry.png
(default /output/entry.png). Exits 0.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.png")
    # MAKEFUN_OUTPUT_DIR is a directory; tolerate a full file path too.
    if out_dir.endswith(".png"):
        dst = out_dir
        os.makedirs(os.path.dirname(dst) or ".", exist_ok=True)
    else:
        os.makedirs(out_dir, exist_ok=True)
        dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
