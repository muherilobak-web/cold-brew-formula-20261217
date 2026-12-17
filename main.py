#!/usr/bin/env python3
"""Write the cold brew concentrate formula entry to entry.txt.

The bounty gate allows at most 180 characters, so the formula is kept
as one explicit constant and its length is validated before anything
is written. The output directory comes from MAKEFUN_OUTPUT_DIR and
falls back to /output, matching how the grader runs this entry.
"""

import os
from pathlib import Path

# Hard limit from the bounty rules; the entry must never exceed it.
MAX_ENTRY_CHARS = 180

# Cold brew concentrate: 1:5 coffee-to-water by weight, long cold
# steep, gentle straining, then diluted 1:2 when served.
ENTRY_TEXT = (
    "100g medium-roast coffee, coarse breadcrumb grind, + 500g cold water "
    "in jar; stir, cover, steep 18h in fridge. Strain; never squeeze "
    "grounds (bitter fines). Dilute 1:2 with water."
)


def validate_entry(text: str) -> None:
    """Fail loudly instead of writing an entry the gate would reject."""
    if not text:
        raise ValueError("entry text must not be empty")
    if len(text) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry text is {len(text)} chars, limit is {MAX_ENTRY_CHARS}"
        )
    if text != text.strip():
        raise ValueError("entry text must not have surrounding whitespace")


def main() -> None:
    validate_entry(ENTRY_TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    # No trailing newline: the file is exactly the entry text.
    entry_path.write_text(ENTRY_TEXT, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
