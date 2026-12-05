"""Planet Earth v2.0 patch note entry.

Writes a single changelog line for Planet Earth v2.0 to /output/entry.txt.
Deterministic, stdlib only, no network, no reads outside this repo.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

PATCH_NOTE = (
    "Fixed a race condition where rain waited until you finished "
    "washing the car to start."
)


def validate(note: str) -> str:
    """Enforce the competition gate: 1-180 chars, one line, not blank."""
    line = note.strip()
    if not line:
        raise ValueError("patch note is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("patch note must be a single line")
    if not 1 <= len(line) <= 180:
        raise ValueError(f"patch note is {len(line)} chars, must be 1-180")
    line.encode("utf-8")  # raises if not valid UTF-8
    return line


def main() -> None:
    note = validate(PATCH_NOTE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(note + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
