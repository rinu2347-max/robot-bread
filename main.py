#!/usr/bin/env python3
"""A Friendly Robot Trying to Bake Bread: deliver the entry image."""

import os
import shutil
from pathlib import Path


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> None:
    """Copy entry.png (next to this file) into the output directory."""
    source = Path(__file__).resolve().parent / "entry.png"
    if source.read_bytes()[:8] != PNG_SIGNATURE:
        raise SystemExit(f"{source} is not a PNG image")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.png")
    header = source.read_bytes()[:24]
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    print(f"wrote {output_dir / 'entry.png'} ({width}x{height}, {source.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
