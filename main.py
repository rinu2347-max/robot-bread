#!/usr/bin/env python3
"""A Friendly Robot Trying to Bake Bread: deliver the entry image."""

import os
import shutil
from pathlib import Path


def main() -> None:
    """Copy entry.png (next to this file) into the output directory."""
    source = Path(__file__).resolve().parent / "entry.png"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.png")
    print(f"wrote {output_dir / 'entry.png'} ({source.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
