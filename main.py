#!/usr/bin/env python3
"""Write the one-line Yelp review judged for this make.fun bounty.

Gate shape: a program at the repository root writes UTF-8 text of
1 to 199 characters, not only whitespace, to ``/output/entry.txt``.
The output directory can be overridden with ``MAKEFUN_OUTPUT_DIR``
for local testing; the judge run uses the ``/output`` default.

The line is a one-star review in the game character's own voice:
the player save-scummed a marriage proposal 23 times, then backed
out anyway, and the character is left living with Mara's memory
of every single attempt.
"""

import os
from pathlib import Path

# The shipped review. One line, English, star-rating energy up front,
# one concrete habit (reloading a dialogue choice), and a final-clause
# reversal: Mara remembers all 23 proposals the player erased.
LINE = (
    "★☆☆☆☆ He saved before I proposed to Mara in front of her father, "
    "reloaded 23 times chasing a better yes, then chose 'Never mind' "
    "— Mara remembers all 23 proposals."
)

MIN_CHARS = 1
MAX_CHARS = 199


def validate_line(line: str) -> bytes:
    """Check one line against every gate row; return its UTF-8 bytes.

    Gate rows: a single line, not only whitespace, and 1 to 199
    characters of UTF-8 text. The round-trip check proves the bytes
    that land on disk decode back to exactly the shipped line, stars
    and em dash included, so the judge reads what was validated here.
    """
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line.strip(), "entry must not be only whitespace"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        f"entry is {len(line)} characters; gate allows "
        f"{MIN_CHARS} to {MAX_CHARS}"
    )
    payload = line.encode("utf-8")
    assert payload.decode("utf-8") == line, "entry must round-trip as UTF-8"
    return payload


def main() -> None:
    """Validate the shipped line, then write it to entry.txt."""
    payload = validate_line(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
