"""Cutest Cat Photo Contest entry.

Copies the entry image into /output/entry.png using only the
Python standard library. The grader runs bare Python, so no
third-party imports are used here.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576


def main():
    with open(SRC, "rb") as fh:
        magic = fh.read(len(PNG_MAGIC))
    if magic != PNG_MAGIC:
        raise SystemExit("entry.png is not a valid PNG (bad magic bytes)")
    if os.path.getsize(SRC) > MAX_BYTES:
        raise SystemExit("entry.png exceeds the 1 MiB limit")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)
    os.chmod(DST, 0o644)


if __name__ == "__main__":
    main()
