"""One Line, Real Laughs: Life With AI Assistants.

Writes the competition entry line to /output/entry.txt.
Python 3.13, standard library only, no network, deterministic.
"""

import os

ENTRY = (
    "I asked my AI to be brutally honest, then spent ten minutes "
    "prompt-engineering it back into agreeing with me."
)

MIN_CHARS = 1
MAX_CHARS = 140

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(entry: str) -> str:
    """Validate the entry text before writing it out."""
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if not entry.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line without newlines")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(entry)}"
        )
    return entry


def main() -> None:
    text = validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
