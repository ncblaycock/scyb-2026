#!/usr/bin/env python3
"""Generate a binary file with random data and a hidden ASCII message."""

import argparse
import os
import random
import sys

HIDDEN_MESSAGE = b"congratulations, you found me. The Password is 4WngCadetsRule"
DEFAULT_OUTPUT = "challenge.bin"
DEFAULT_SIZE = 64 * 1024  # 64 KiB


def build_binary(size: int, message: bytes) -> bytes:
    if size < len(message) + 2:
        raise ValueError(
            f"File size ({size}) must be larger than message length ({len(message) + 2})"
        )

    data = bytearray(os.urandom(size))

    # Place the message at a random offset with null bytes on both sides so
    # `strings` treats it as its own printable run.
    max_offset = size - len(message) - 1
    offset = random.randint(1, max_offset)

    data[offset - 1] = 0x00
    data[offset : offset + len(message)] = message
    data[offset + len(message)] = 0x00

    return bytes(data)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Create a binary file with random data and a hidden message."
    )
    parser.add_argument(
        "-o",
        "--output",
        default=DEFAULT_OUTPUT,
        help=f"Output file path (default: {DEFAULT_OUTPUT})",
    )
    parser.add_argument(
        "-s",
        "--size",
        type=int,
        default=DEFAULT_SIZE,
        help=f"Total file size in bytes (default: {DEFAULT_SIZE})",
    )
    args = parser.parse_args()

    try:
        payload = build_binary(args.size, HIDDEN_MESSAGE)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    with open(args.output, "wb") as outfile:
        outfile.write(payload)

    print(f"Wrote {len(payload)} bytes to {args.output}")
    print(f'Run: strings {args.output}')
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
