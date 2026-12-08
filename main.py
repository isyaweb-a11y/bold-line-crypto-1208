#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction to /output/entry.txt.
Stdlib only; no network, no secrets, no input files.
"""

import os

LINE = (
    "By September 2027, an AI agent will pay its own cloud bill from a crypto "
    "wallet it controls \u2014 the first machine to earn and spend money with no "
    "human ever touching a transaction."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
