#!/usr/bin/env python3
"""Write a one-line excuse for eating the last Christmas cookie."""

import os
from pathlib import Path

LINE = (
    "The last Christmas cookie whispered, "
    "'Take me before Grandma counts again.' I'm no snitch."
)


def main() -> None:
    # The gate counts characters, so validate the exact string we write.
    if not 1 <= len(LINE) <= 120 or not LINE.strip():
        raise ValueError("entry must be 1-120 non-blank characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
