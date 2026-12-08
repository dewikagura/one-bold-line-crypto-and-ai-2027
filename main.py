#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

The program writes exactly one line -- a bold prediction for crypto and
AI in 2027 -- to /output/entry.txt. Deterministic: no input, no clock,
no randomness; the same bytes on every run.
"""

import os

ENTRY = (
    "By June 2027, an AI agent will pay a $1 million fee for a single "
    "Bitcoin transaction, outbidding every human for block space to "
    "settle its own trade."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
