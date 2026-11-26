"""One-line entry for the make.fun bounty
u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Never writes into the repository itself (the grader mounts it read-only).
"""

import os
import unicodedata

ENTRY = "My calendar ate the invite, my camera filed a restraining order, and ticket #4821 says the meeting was never real."


def main():
    text = ENTRY
    if not (1 <= len(text) <= 200):
        raise ValueError("entry must be 1-200 characters")
    if any(unicodedata.category(ch) == "Cf" or ch == "\u00a0" for ch in text):
        raise ValueError("invisible formatting character in entry")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # UTF-8 round-trip: read the bytes back and confirm they match exactly.
    with open(path, "rb") as f:
        raw = f.read()
    if raw.decode("utf-8") != text:
        raise ValueError("entry round-trip mismatch")


if __name__ == "__main__":
    main()
