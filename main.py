"""Write the one-line restart popup entry for the make.fun bounty.

The entry is a single plain-text line (155 characters, within the
199-character limit) written to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "Restart required to install updates. Your 40 unsaved tabs will be "
    "remembered fondly. You had all week to save them; we chose now, "
    "mid-deadline, on purpose."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
