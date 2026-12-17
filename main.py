#!/usr/bin/env python3
"""Write the pillow's one-line alibi to entry.txt."""

from pathlib import Path

ENTRY = (
    "Three alarms went off in my pillowcase, Your Honor; he slept through "
    "every one, then blamed the only coworker who showed up on time."
)


def validate(text: str) -> None:
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1 to 160 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")


def main() -> None:
    validate(ENTRY)
    primary = Path("/output/entry.txt")
    fallback = Path(__file__).resolve().parent / "entry.txt"
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
