"""Cutest Cat Photo Contest entry.

Copies the entry photo (entry.png, a new close-up kitten portrait
generated for this submission) to /output/entry.png for the judge.
Standard library only.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
