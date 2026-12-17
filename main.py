#!/usr/bin/env python3
"""Write one line: a Wi-Fi router's confession for dying at the worst moment."""

import os
from pathlib import Path

ENTRY = (
    "I died at the final twist because you buried me behind a fish tank "
    "for three movie nights, named me LivingRoom_5G, and still blame me "
    "when your microwave eats my soul."
)


def validate(entry: str) -> str:
    """Gate: reject unless entry is one non-empty line of at most 280 characters.

    Empty and whitespace-only entries are refused, as is any entry carrying
    a control character (C0 controls such as tab/newline, or DEL) anywhere
    in the text, so the written file is always exactly one printable line.
    """
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in entry):
        raise ValueError("entry must not contain control characters")
    if len(entry) > 280:
        raise ValueError(f"entry must be at most 280 characters, got {len(entry)}")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(entry + "\n", encoding="utf-8")
    print(entry)
    print(f"Wrote {len(entry)} characters to {output_path}")


if __name__ == "__main__":
    main()
