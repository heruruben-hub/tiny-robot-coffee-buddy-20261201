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
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")

# Expected sha256 of the shipped artwork, so a corrupted or swapped file
# is caught instead of silently submitted.
EXPECTED_SHA256 = "67590e08958390d491f988936e33a48a544fffe52e4cbff55dc6dc5af05fd946"

# The gate the competition seals: a square PNG, at most 1024x1024 pixels
# and at most 1 MiB (1,048,576 bytes). Validated before copying, so a bad
# file fails loudly here instead of being graded invalid.
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1_048_576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def read_png_dimensions(data: bytes) -> tuple[int, int]:
    """Return (width, height) read from a PNG's IHDR chunk.

    Raises ValueError when the bytes are not a PNG or the header is
    truncated, so a non-image or damaged file never reaches the output.
    """
    if data[:8] != PNG_SIGNATURE or len(data) < 24:
        raise ValueError("not a PNG file (bad signature or truncated header)")
    # IHDR is the first chunk: 4-byte length, "IHDR", then width and
    # height as big-endian unsigned 32-bit integers.
    if data[12:16] != b"IHDR":
        raise ValueError("not a PNG file (first chunk is not IHDR)")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def validate_artwork(data: bytes) -> str:
    """Check size, dimensions and hash of the shipped artwork.

    Returns the sha256 hex digest. Raises ValueError with a clear
    message when any check fails.
    """
    if len(data) > MAX_BYTES:
        raise ValueError(
            f"artwork too large: {len(data)} bytes (limit {MAX_BYTES})"
        )
    width, height = read_png_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"artwork is {width}x{height}, "
            f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(
            f"artwork sha256 mismatch: got {digest}, "
            f"expected {EXPECTED_SHA256}"
        )
    return digest


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"error: artwork not found: {SOURCE}", file=sys.stderr)
        return 1

    with open(SOURCE, "rb") as fh:
        data = fh.read()
    try:
        digest = validate_artwork(data)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    size = os.path.getsize(DEST)
    print(f"wrote {DEST} ({size} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
