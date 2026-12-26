"""Entry for make.fun: One Sentence: The Lie You Tell Yourself Every Morning

Writes one original line to /output/entry.txt.
Standard library only. Deterministic. Never removes the output directory.
"""

import os
import sys

ENTRY = "I'll just sit on the edge of the bed until I wake up properly, I tell myself, and three minutes later I'm horizontal again, one sock on, the other still in my hand like I was mid-sentence."
MAX_CHARS = 240


def main() -> int:
    if not (1 <= len(ENTRY) <= MAX_CHARS) or not ENTRY.strip():
        print("entry fails the character gate", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
