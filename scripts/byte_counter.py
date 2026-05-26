#!/usr/bin/env python3
"""
byte_counter.py — validate Amazon backend search-term byte budget.

Amazon caps backend search terms at 250 BYTES total (not characters).
ASCII chars = 1 byte; accented and non-Latin chars = 2-4 bytes (UTF-8).

Usage:
    python byte_counter.py "your backend search terms here"
    python byte_counter.py --file backend.txt

Output:
    243 / 250 bytes  PASS
    267 / 250 bytes  FAIL (cut 17 bytes)
"""

import argparse
import sys


def byte_count(s: str) -> int:
    return len(s.encode("utf-8"))


def main():
    parser = argparse.ArgumentParser(description="Validate Amazon backend search terms byte count")
    parser.add_argument("text", nargs="?", help="The backend search term string")
    parser.add_argument("--file", "-f", help="Read string from file")
    parser.add_argument("--limit", "-l", type=int, default=250, help="Byte limit (default 250)")
    args = parser.parse_args()

    if args.file:
        with open(args.file, "r", encoding="utf-8") as fh:
            s = fh.read().strip()
    elif args.text:
        s = args.text
    else:
        parser.error("Provide a string or --file")

    bc = byte_count(s)
    limit = args.limit
    status = "PASS" if bc <= limit else "FAIL"

    print(f"{bc} / {limit} bytes  {status}")
    if bc > limit:
        print(f"Cut {bc - limit} bytes to comply.")
        # Diagnostic: show tokens with byte cost
        print("\nToken byte breakdown (highest cost first):")
        tokens = s.split()
        sized = sorted(
            ((byte_count(t), t) for t in tokens), key=lambda x: -x[0]
        )
        for b, t in sized[:10]:
            print(f"  {b:4d} bytes  {t}")
        sys.exit(1)
    else:
        print(f"You have {limit - bc} bytes of headroom.")
        sys.exit(0)


if __name__ == "__main__":
    main()
