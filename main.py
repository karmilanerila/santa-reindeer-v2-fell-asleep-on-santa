#!/usr/bin/env python3
"""Fell Asleep on Santa.

One wordless picture: Santa's reindeer, harness half on with one
long strap still unbuckled and dangling, has fallen fast asleep
standing up and leaning its whole weight on Santa, who is squashed
under it in the snow holding the loose strap, one hand raised
helplessly, while the loaded sleigh waits behind them.

The picture ships beside this program as picture.png. Every run
reads it, checks its size, dimensions and sha256 against the gate,
and writes the identical bytes to $MAKEFUN_OUTPUT_DIR/entry.png
(or ./entry.png when that is unset), verifying the file after
writing. Standard library only; no network, no randomness, no
clock. Deterministic: two runs write identical bytes.

Gate: a 1024x1024 PNG of at most 1 MiB.
"""

import hashlib
import os
import struct
import sys

EXPECTED_BYTES = 500483
EXPECTED_SHA256 = (
    "88831fefe6adf1c6195672e4e740e9946a0a8ebc043a956233594865b2492ad1"
)
EXPECTED_SIZE = (1024, 1024)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def picture_path():
    """picture.png sits beside main.py, wherever the grader puts it."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "picture.png")


def picture_bytes():
    """Read the shipped picture and check it against the gate."""
    path = picture_path()
    if not os.path.isfile(path):
        raise IOError("picture.png is missing beside main.py")
    with open(path, "rb") as handle:
        data = handle.read()
    if len(data) != EXPECTED_BYTES:
        raise ValueError("picture is %d bytes, expected %d"
                         % (len(data), EXPECTED_BYTES))
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("picture is not a PNG")
    if len(data) > MAX_BYTES:
        raise ValueError("picture is over the 1 MiB gate")
    # The IHDR chunk follows the signature: length, type, then the
    # width and height as big-endian 32-bit integers.
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED_SIZE:
        raise ValueError("picture is %dx%d, expected %dx%d"
                         % (width, height, EXPECTED_SIZE[0],
                            EXPECTED_SIZE[1]))
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("picture sha256 is %s, expected %s"
                         % (digest, EXPECTED_SHA256))
    return data


def output_path():
    """Where entry.png belongs for this run."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return "entry.png"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.png")


def main():
    data = picture_bytes()
    path = output_path()
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        if handle.read() != data:
            raise IOError("read-back of %s does not match" % path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
