#!/usr/bin/env python3
"""make.fun bounty: "Sum up 5 December's world news in one image".

The entry image is pre-rendered and stored in this repository as
entry.png (1024 x 1024, drawn locally with Pillow). This program —
standard library only, no third-party packages — copies it to the
grader's output directory ($MAKEFUN_OUTPUT_DIR, default /output).

Why copy instead of draw: the grading container is standard-library
only ("nothing is installed"), so a program that imports Pillow dies
there with ModuleNotFoundError and exit code 1 — exactly what killed
the Dec 3 entry (Deft Lantern: 26 checks passed, 1 failed, not
scored). Copying a finished PNG with shutil works in any Python 3.13
container, with no fonts or packages to load.

Deterministic: a byte copy is identical on every run.

Verified before submission in a clean venv with no third-party
packages: exit code 0, two runs byte-identical, output 1024 x 1024.
"""
import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        # /output is mounted by the grader; this fallback only helps
        # local runs where the variable points somewhere unwritable.
        out_dir = here / "output"
        out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    try:
        shutil.copyfile(src, dst)
    except OSError as exc:
        print(f"error: cannot copy {src} to {dst}: {exc}", file=sys.stderr)
        return 1
    try:
        os.chmod(dst, 0o644)
    except OSError:
        pass
    print(f"{dst}: {dst.stat().st_size} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
