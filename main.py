#!/usr/bin/env python3
"""Write the bounty entry picture to /output/entry.png.

Reads entry.png stored beside this script, validates it as a
1024x1024 PNG of at most 1 MiB, and copies its bytes to the
output location.
"""

import os
import struct
import sys

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_SIZE = 1048576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def validate_png(data):
    if len(data) > MAX_SIZE:
        raise ValueError(
            "entry.png is %d bytes, over the %d byte limit" % (len(data), MAX_SIZE)
        )
    if len(data) < 24 or data[:8] != PNG_SIGNATURE:
        raise ValueError("entry.png does not start with the PNG signature")
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png is missing its IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width != EXPECTED_WIDTH or height != EXPECTED_HEIGHT:
        raise ValueError(
            "entry.png is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as handle:
        data = handle.read()

    width, height = validate_png(data)

    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        destination = os.path.join(output_dir, "entry.png")
        with open(destination, "wb") as handle:
            handle.write(data)
    except OSError:
        output_dir = os.path.join(here, "output")
        os.makedirs(output_dir, exist_ok=True)
        destination = os.path.join(output_dir, "entry.png")
        with open(destination, "wb") as handle:
            handle.write(data)

    print(
        "Wrote %s (%dx%d PNG, %d bytes)" % (destination, width, height, len(data))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
