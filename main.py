"""Cutest Cat Photo Contest entry.

Copies the entry photo (entry.png, a new close-up kitten portrait
generated for this submission) to /output/entry.png for the judge.
Standard library only.
"""

import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_DIMENSION = 1024
MAX_BYTES = 1048576

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)

    # Validate the copied output: PNG signature, IHDR dimensions,
    # and size limit (stdlib only — no PIL in the grader sandbox).
    with open(DST, "rb") as f:
        data = f.read()
    if data[:8] != PNG_SIGNATURE:
        print("error: /output/entry.png is not a PNG file", file=sys.stderr)
        raise SystemExit(1)
    if len(data) < 24 or data[12:16] != b"IHDR":
        print("error: /output/entry.png has no valid IHDR chunk", file=sys.stderr)
        raise SystemExit(1)
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        print(
            "error: image %dx%d exceeds %dx%d limit" % (width, height, MAX_DIMENSION, MAX_DIMENSION),
            file=sys.stderr,
        )
        raise SystemExit(1)
    if len(data) > MAX_BYTES:
        print(
            "error: image %d bytes exceeds %d byte limit" % (len(data), MAX_BYTES),
            file=sys.stderr,
        )
        raise SystemExit(1)
    print("wrote %s (%d bytes, %dx%d)" % (DST, len(data), width, height))


if __name__ == "__main__":
    main()
