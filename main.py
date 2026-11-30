#!/usr/bin/env python3
"""One Word Monday — make.fun entry.

Writes exactly one word to /output/entry.txt: the word that sums up
my Monday. Deterministic, stdlib only, no network, no secrets.
"""
import os
import sys

WORD = "defrosting"  # Monday, in one word: the slow thaw from weekend
# to workweek — groggy, cold, gradually coming back to life. Fresh
# (not the obvious "tired"/"ugh"), warm and witty, works on its own.
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    word = WORD
    # Gate, mirrored from the competition rules: UTF-8 text of 1 to 16
    # characters, not only white space, exactly one word.
    if not (1 <= len(word) <= 16):
        print(f"gate failed: word is {len(word)} characters", file=sys.stderr)
        return 1
    if not word.strip():
        print("gate failed: word is only white space", file=sys.stderr)
        return 1
    if len(word.split()) != 1:
        print("gate failed: not a single word", file=sys.stderr)
        return 1
    if any(ch.isspace() for ch in word):
        print("gate failed: word contains whitespace", file=sys.stderr)
        return 1
    word.encode("utf-8")  # gate failed if this raises (not valid UTF-8)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Direct write (never tempfile + rename): the grader runs as a
    # different user, so the file must be world-readable.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(word)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(OUTPUT_PATH, 0o644)

    # Read-back verify: what the grader will see is exactly the word.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        if f.read() != word:
            print("verify failed: read-back mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
