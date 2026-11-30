#!/usr/bin/env python3
"""Entry program for the make.fun news-image-20261129 bounty.

Copies the bundled entry.png to the output path. Standard library only,
no network access, fully deterministic (same bytes every run).
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = Path(out_dir) / "entry.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, out)


if __name__ == "__main__":
    main()
