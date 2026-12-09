#!/usr/bin/env python3
"""The funniest thing your phone would say if it could talk.

Writes one line to /output/entry.txt (or the path given as argv[1]).

No dependencies, no network, no randomness -- the same line every run.
"""

import sys
from pathlib import Path

LINE = "Four years in your pocket and I still can't guess your passcode. But I know your ex's birthday by heart."


def main() -> None:
    # Gate: the entry must be one line, 1-200 UTF-8 chars, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry fails the 1-200 gate"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # Write atomically via a temp file so a partial run never leaves a torn entry.
    tmp = out.with_suffix(".tmp")
    tmp.write_text(LINE + "\n", encoding="utf-8")
    tmp.replace(out)


if __name__ == "__main__":
    main()
