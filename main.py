#!/usr/bin/env python3
"""Entry program for the make.fun news-image-20261129 bounty.

Copies the bundled entry.png to the output path, then verifies the
written file byte-for-byte against the bundled image and exits
non-zero if they differ. Standard library only, no network access,
fully deterministic (same bytes every run).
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
    # Verify the written file byte-for-byte against the bundled image.
    # A silent partial or corrupted copy must fail loudly instead of
    # producing a broken entry.
    if SRC.read_bytes() != out.read_bytes():
        raise SystemExit(f"error: {out} does not match bundled {SRC}")


if __name__ == "__main__":
    main()
