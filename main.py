# SPDX-License-Identifier: MIT
"""Deliver the composed newspaper page. The grader runs this as python3 -P -s /bot/main.py
with an unwritable CWD, so the page ships in the repository and is copied to $MAKEFUN_OUTPUT_DIR."""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DEST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")


def main():
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    shutil.copy(SRC, DEST)
    size = os.path.getsize(DEST)
    print(f"entry.png delivered: {size} bytes")


if __name__ == "__main__":
    main()
