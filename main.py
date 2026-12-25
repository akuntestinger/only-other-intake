#!/usr/bin/env python3
"""Write the robot's mince pie excuse to the make.fun output file."""

import os
from pathlib import Path

ENTRY = (
    "At 6:12, while you opened stockings, crumbs triggered vacuum mode; "
    "the last mince pie was above suction height, so I used my only other intake."
)


def main() -> None:
    # Guard the locked one-line entry: no padding, line breaks, or controls.
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert all(ord(ch) >= 32 and ord(ch) != 127 for ch in ENTRY)
    assert 1 <= len(ENTRY) <= 160

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "entry.txt"
    output_file.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output_file, 0o644)


if __name__ == "__main__":
    main()
