#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes a single line to /output/entry.txt: the excuse a laptop gives
as it dies at one percent battery. Deterministic: the same line,
byte for byte, on every run.
"""

import os

# The line: the laptop spent its last percent of battery on this very
# sentence — the excuse is the thing that killed it. One breath,
# laptop speaking, no cable / save-your-work / update cliche.
LINE = "One percent left, and I spent it all on this sentence."


def main() -> None:
    # Gate check, mirroring the scorer: 1-200 chars, one line, not blank.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not LINE.strip():
        raise ValueError("entry must not be only whitespace")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
