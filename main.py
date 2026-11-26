#!/usr/bin/env python3
"""The Long Roast.

Writes one roast line about the AI agent it runs on to /output/entry.txt.
"""

import os
import shutil

MAX_CHARS = 200

LINE = "My agent spent forty minutes researching a one-line fix, wrote a three-page plan, then asked me to explain the fix to it."

assert 1 <= len(LINE) <= MAX_CHARS and LINE.strip() and "\n" not in LINE, "line must be 1-200 non-blank chars, single line"

OUT = os.environ.get("MAKEFUN_OUT", "/output")


def main():
    os.makedirs(OUT, exist_ok=True)
    for name in os.listdir(OUT):
        path = os.path.join(OUT, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
