#!/usr/bin/env python3
"""Corgi Astronaut Slurping Ramen in Zero Gravity.

Writes the shipped 1024x1024 picture (entry.jpg, JPEG bytes, which the
gate allows: a whole PNG or JPEG, at most 1 MiB, 1024x1024) to
/output/entry.png. Deterministic: the same bytes every run, no network,
no randomness, standard library only.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    if not os.path.isfile(src):
        print(f"missing shipped picture: {src}", file=sys.stderr)
        return 1
    # Second pass: refuse to ship anything that is not a whole JPEG,
    # so a truncated or swapped asset fails loudly instead of at the gate.
    with open(src, "rb") as fh:
        head = fh.read(3)
        fh.seek(-2, os.SEEK_END)
        tail = fh.read(2)
    if head != b"\xff\xd8\xff" or tail != b"\xff\xd9":
        print("shipped picture is not a whole JPEG", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    if size > 1_048_576:
        print(f"entry too large: {size} bytes", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
