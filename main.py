#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry.

Writes a single dramatic, funny line in the voice of a neglected
houseplant to /output/entry.txt (gate: 1 to 140 characters).
"""

import os

# Gate: 1 to 140 characters, one line in the plant's own voice,
# about the neglect itself.
LINE = ("Three weeks without water and you call THIS care? I am "
        "photosynthesizing out of sheer spite now.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
