#!/usr/bin/env python3
"""One-line office joke entry.

Writes the joke, and nothing else, to entry.txt under the output
directory. No trailing newline, no randomness, no network, no clock.
"""

import os
from pathlib import Path

LINE = "The deadline has moved so often it's now listed on the org chart above my manager."


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"joke must be 1-200 chars, got {len(text)}")
    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(text.encode("utf-8"))
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
