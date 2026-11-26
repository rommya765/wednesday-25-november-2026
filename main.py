#!/usr/bin/env python3
"""Entry program for make.fun's "Sum up 25 November's world news in one
image" bounty (news-image-20261125).

The grading sandbox is standard-library only and has no network, so the
front-page image is drawn beforehand by render.py (kept in this
repository, next to this file) and shipped as entry.png. This program
copies those exact bytes to the output location the grader reads.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.png")


def main():
    dest = output_path()
    folder = os.path.dirname(dest)
    if folder:
        os.makedirs(folder, exist_ok=True)
    shutil.copyfile(SOURCE, dest)
    # Verify the copy landed byte for byte: the grader runs this program
    # twice and requires identical output, and a short or partial copy
    # would fail the image gate silently.
    with open(SOURCE, "rb") as fh:
        expected = fh.read()
    with open(dest, "rb") as fh:
        written = fh.read()
    if written != expected:
        raise SystemExit("copy verification failed: output differs from entry.png")


if __name__ == "__main__":
    main()
