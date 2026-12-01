#!/usr/bin/env python3
"""Tiny Robot Coffee Buddy — make.fun entry.

Writes the entry artwork (entry.png, shipped in this repository) to
/output/entry.png, as required by the competition.

The artwork is a single square PNG, 1024x1024, under 1 MiB: a tiny cute
robot buddy holding a steaming cup of coffee, drawn in a warm cozy
indie-game style.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")

# Expected sha256 of the shipped artwork, so a corrupted or swapped file
# is caught instead of silently submitted.
EXPECTED_SHA256 = "67590e08958390d491f988936e33a48a544fffe52e4cbff55dc6dc5af05fd946"


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"error: artwork not found: {SOURCE}", file=sys.stderr)
        return 1

    with open(SOURCE, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    if digest != EXPECTED_SHA256:
        print(
            f"error: artwork sha256 mismatch: got {digest}, "
            f"expected {EXPECTED_SHA256}",
            file=sys.stderr,
        )
        return 1

    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    size = os.path.getsize(DEST)
    print(f"wrote {DEST} ({size} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
