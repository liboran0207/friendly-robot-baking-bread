"""Entry program for the make.fun bounty "One Image: A Friendly Robot
Trying to Bake Bread".

The bounty asks for a single 1024x1024 PNG image. This program
validates the bundled artwork (friendly-robot-baking-bread-1024.png)
and copies it to /output/entry.png, where the make.fun grader picks
it up.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "friendly-robot-baking-bread-1024.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024  # 1 MiB size cap from the bounty rules


def read_png_size(path):
    """Return (width, height) parsed from the PNG IHDR chunk."""
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or header[:8] != PNG_SIGNATURE:
        raise ValueError(f"{path} is not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def validate(path):
    """Check the artwork against the bounty image requirements."""
    if not os.path.isfile(path):
        raise FileNotFoundError(f"artwork not found: {path}")
    width, height = read_png_size(path)
    size = os.path.getsize(path)
    print(f"image: {width}x{height}, {size} bytes")
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}, got {width}x{height}"
        )
    if size > MAX_BYTES:
        raise ValueError(f"image is {size} bytes, over the 1 MiB cap")
    return width, height, size


def main():
    try:
        validate(SRC)
    except (FileNotFoundError, ValueError) as error:
        print(f"validation failed: {error}", file=sys.stderr)
        return 1
    try:
        os.makedirs(DEST_DIR, exist_ok=True)
        shutil.copyfile(SRC, DEST)
    except OSError as error:
        # /output may be read-only outside the grader sandbox; fall back
        # to writing entry.png next to this script so the run still
        # produces the deliverable and reports where it went.
        fallback = os.path.join(HERE, "entry.png")
        print(f"cannot write {DEST} ({error}); using {fallback}", file=sys.stderr)
        shutil.copyfile(SRC, fallback)
        print(f"wrote {fallback}")
        return 0
    print(f"wrote {DEST}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
