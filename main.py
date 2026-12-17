"""The Pillow's Alibi: One Funny Line (make.fun program/v1 entry).

Pure Python standard library, no dependencies, no network.
Writes one funny line, spoken by the pillow defending itself for
making its owner late, to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "I didn't make him late; he drooled on me, flipped me for the "
    "cold side at 6:58, then took the snooze button's nine-minute bribe."
)

MAX_CHARS = 160

# The pillow's own evidence, in order: the drool it endured, the
# cold-side flip at a precise minute, and the snooze bribe it blames.
REQUIRED_PARTS = ("late", "drooled on me", "cold side", "6:58", "snooze", "bribe")


def validate(entry: str) -> str:
    """Hold the line to the gate: one line, 1-160 chars, not blank."""
    if not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, gate allows {MAX_CHARS}")
    missing = [part for part in REQUIRED_PARTS if part not in entry]
    if missing:
        raise ValueError(f"entry is missing the pillow's evidence: {missing}")
    if not entry.endswith("."):
        raise ValueError("entry must land as one finished sentence")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
