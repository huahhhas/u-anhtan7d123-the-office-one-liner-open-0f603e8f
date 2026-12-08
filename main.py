#!/usr/bin/env python3
"""The Office One-Liner Open entry.

Deterministic, stdlib only, no network. Writes exactly one original
office joke (1-280 chars) to /output/entry.txt.
"""

import os

JOKE = (
    "My manager said there's no budget for raises, "
    "then expensed a $400 chair for his back. "
    "My back's been here three years longer — "
    "on a chair older than the interns."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
