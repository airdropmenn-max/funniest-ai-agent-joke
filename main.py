"""One-liner entry: the funniest AI agent joke.

Writes a single joke about AI agents (one line, under 280 characters)
to entry.txt in the output directory.
"""

import os
import sys

JOKE = "My AI agent cited three sources: two don't exist, and the third is my AI agent."


def main():
    # Gate guard: the entry must be 1-280 characters, not only whitespace.
    if not (1 <= len(JOKE) <= 280 and JOKE.strip()):
        raise SystemExit("entry joke fails the 1-280 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
