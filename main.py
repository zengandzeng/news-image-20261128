#!/usr/bin/env python3
"""Sum up 28 November 2026 world news in one image.

Deterministic entry for make.fun bounty news-image-20261128.
Copies the bundled image to /output/entry.png, byte-for-byte,
so two runs produce identical output. No network access.
"""
import pathlib
import shutil
import sys

SRC = pathlib.Path(__file__).resolve().parent / "source.png"
OUT = pathlib.Path("/output/entry.png")


def main() -> int:
    if not SRC.is_file():
        print(f"missing bundled image: {SRC}", file=sys.stderr)
        return 1
    OUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
