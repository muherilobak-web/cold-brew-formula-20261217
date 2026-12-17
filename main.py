#!/usr/bin/env python3
"""Write the cold brew concentrate formula entry to entry.txt."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "100g medium-roast coffee, coarse breadcrumb grind, + 500g cold water "
    "in jar; stir, cover, steep 18h in fridge. Strain; never squeeze "
    "grounds (bitter fines). Dilute 1:2 with water."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY_TEXT, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
