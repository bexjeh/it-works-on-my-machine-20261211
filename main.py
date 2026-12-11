#!/usr/bin/env python3
"""It Works on My Machine: one-line excuse entry.

Writes a single confession line to entry.txt in MAKEFUN_OUTPUT_DIR.
"""

import os


def main():
    line = "It works on my machine: the API key lives only in my .bashrc, and it broke at 9 a.m. while the CEO watched."
    # One specific confession: the key never left my laptop; hour 9 a.m.; witness the CEO.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
