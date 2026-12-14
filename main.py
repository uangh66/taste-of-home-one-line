#!/usr/bin/env python3
"""Print the Taste of Home line and write it to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Grandma's pork dumplings taste like home because she hides a spoonful "
    "of jellied broth in every filling, so each bite bursts soupy—and she "
    "counts them like we might steal one. We do."
)


def validate(line: str) -> None:
    """Fail loudly if the entry ever stops being one non-empty line."""
    if not line.strip():
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} characters; limit is 200")


def main() -> None:
    validate(LINE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
