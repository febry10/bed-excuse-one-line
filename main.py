#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up.

Writes one funny line — the bed's own excuse, in the bed's voice — to
/output/entry.txt (or $OUTPUT_DIR/entry.txt for local runs).

The line:
    The pillow testified: you've been drooling on it since 2 a.m., which
    under blanket law counts as a binding contract, so you're staying.

Craft: one concrete, specific detail (drooling since 2 a.m.) + deadpan
tone + a sharp twist (blanket law / binding contract). No confession,
no mocking punchline — the bed is a deadpan bureaucrat, not a heckler.

Standard library only.
"""

import os
import sys

LINE = (
    "The pillow testified: you've been drooling on it since 2 a.m., "
    "which under blanket law counts as a binding contract, so you're staying."
)


def main() -> int:
    line = LINE.strip()

    # Gate assertions (mirrors the sealed scorer): 1-280 chars, one line,
    # not only whitespace.
    assert 1 <= len(line) <= 280, f"line must be 1-280 chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.strip(), "line must not be only whitespace"
    assert line == LINE, "line must not have leading or trailing whitespace"

    # Honor the kit's documented output variable first, then the local one.
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR", "/output")
    )
    os.makedirs(output_dir, exist_ok=True)

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)

    # Self-check: round-trip verification.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == line, (
        f"round-trip mismatch: file holds {written!r}, expected {line!r}"
    )

    # Byte-size guard: the file on disk must hold exactly the line's
    # UTF-8 bytes — no extra bytes (BOM, trailing newline) may sneak in.
    assert os.path.getsize(path) == len(line.encode("utf-8")), (
        f"byte-size mismatch: file is {os.path.getsize(path)} bytes, "
        f"line is {len(line.encode('utf-8'))} UTF-8 bytes"
    )

    print(f"Wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
