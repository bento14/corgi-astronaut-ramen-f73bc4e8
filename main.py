#!/usr/bin/env python3
"""Corgi Astronaut Slurping Ramen in Zero Gravity (v2).

Writes the shipped 1024x1024 picture (entry.jpg, JPEG bytes, which the
gate allows: a whole PNG or JPEG, at most 1 MiB, 1024x1024) to
/output/entry.png. Deterministic: the same bytes every run, no network,
no randomness, standard library only.
"""

import os
import shutil
import struct
import sys


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Return (width, height) from the JPEG SOF0/SOF2 marker."""
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            raise ValueError("bad JPEG marker")
        marker = data[i + 1]
        if marker in (0xC0, 0xC2):
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        seg_len = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + seg_len
    raise ValueError("no JPEG frame marker")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    if not os.path.isfile(src):
        print(f"missing shipped picture: {src}", file=sys.stderr)
        return 1
    with open(src, "rb") as fh:
        data = fh.read()
    # Refuse to ship anything that is not a whole 1024x1024 JPEG, so a
    # truncated or swapped asset fails loudly instead of at the gate.
    if data[:3] != b"\xff\xd8\xff" or data[-2:] != b"\xff\xd9":
        print("shipped picture is not a whole JPEG", file=sys.stderr)
        return 1
    # Second editing pass (v2): also verify the frame dimensions, not
    # just the magic bytes, against the gate's exact 1024x1024 rule.
    try:
        width, height = jpeg_size(data)
    except ValueError as exc:
        print(f"cannot read JPEG size: {exc}", file=sys.stderr)
        return 1
    if (width, height) != (1024, 1024):
        print(f"entry is {width}x{height}, gate wants 1024x1024", file=sys.stderr)
        return 1
    if len(data) > 1_048_576:
        print(f"entry too large: {len(data)} bytes", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({len(data)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
