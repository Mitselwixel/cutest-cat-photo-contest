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


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)
    os.chmod(DST, 0o644)


if __name__ == "__main__":
    main()
