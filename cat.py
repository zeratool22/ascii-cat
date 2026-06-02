#!/usr/bin/env python3
"""
cat.py — Print a friendly ASCII cat to your terminal.

Usage:
    python3 cat.py           # print the default cat
    python3 cat.py --random  # pick a random cat from the file
    python3 cat.py --list    # list all available cat blocks
"""

import argparse
import random
import sys
from pathlib import Path

CAT_FILE = Path(__file__).parent / "cat.txt"

DELIM = "-" * 60


def split_blocks(text: str) -> list[str]:
    """Split the cat file into individual ASCII art blocks."""
    blocks = [b.strip("\n") for b in text.split(DELIM) if b.strip()]
    return blocks


def main() -> int:
    parser = argparse.ArgumentParser(description="Print an ASCII cat.")
    parser.add_argument(
        "--random", action="store_true", help="Pick a random cat from the file."
    )
    parser.add_argument(
        "--list", action="store_true", help="List all available cat blocks."
    )
    args = parser.parse_args()

    if not CAT_FILE.exists():
        print(f"Error: {CAT_FILE} not found.", file=sys.stderr)
        return 1

    blocks = split_blocks(CAT_FILE.read_text(encoding="utf-8"))

    if args.list:
        print(f"Found {len(blocks)} cat blocks:")
        for i, block in enumerate(blocks, 1):
            first_line = block.splitlines()[0] if block else ""
            print(f"  [{i}] {first_line[:50]}")
        return 0

    chosen = random.choice(blocks) if args.random else blocks[0]
    print(chosen)
    return 0


if __name__ == "__main__":
    sys.exit(main())
