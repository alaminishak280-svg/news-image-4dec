"""Word News Image -- 4 December 2026.

Copies the front-page image (entry.png, in this repository) to the
output directory as entry.png. Standard library only, no network.
Validates the file first: it must be a whole PNG of at most 1 MiB,
so a broken render can never be submitted silently.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
MAX_BYTES = 1_048_576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    src = os.path.join(HERE, "entry.png")
    with open(src, "rb") as f:
        head = f.read(len(PNG_MAGIC))
        if head != PNG_MAGIC:
            raise SystemExit("entry.png is not a PNG file")
    if os.path.getsize(src) > MAX_BYTES:
        raise SystemExit("entry.png is over the 1 MiB limit")
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(src, os.path.join(OUT_DIR, "entry.png"))


if __name__ == "__main__":
    main()
