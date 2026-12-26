#!/usr/bin/env python3
"""Santa blames the reindeer who proofread the wish list.

Revision: tightened the excuse so every clause earns its place --
Santa owns it just enough ("my bad"), a named culprit takes the
fall, and the misreading is close enough to the real gift that the
wrong present follows from it. PlayStation misheard as "hay
station" explains the oats; the reindeer's refusal to apologize is
the tag that makes it Santa's problem, not just a mix-up.
"""

import os
from pathlib import Path

CULPRIT = "Prancer"
WANTED = "PlayStation"
HEARD = "hay station"
WRONG_GIFT = "a sack of premium oats"

LINE = (
    f"Ho ho ho, my bad — {CULPRIT} read your list and swore "
    f"'{WANTED}' said '{HEARD},' so {WRONG_GIFT} it is — "
    "he's still telling the other reindeer he nailed it."
)

# The gate: UTF-8 text of 1 to 200 characters, one funny line.
MAX_CHARS = 200


def validate(line: str) -> str:
    """Fail loudly rather than write an entry the gate would reject."""
    if not line.strip():
        raise ValueError("entry is empty")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate is {MAX_CHARS}")
    return line


def write_entry(line: str) -> Path:
    """Write to /output/entry.txt, with a local fallback.

    OUTPUT_PATH overrides the destination for local testing. If the
    default /output location is not writable (running outside the
    harness), fall back to ./output/entry.txt instead of crashing.
    """
    override = os.environ.get("OUTPUT_PATH")
    candidates = [Path(override)] if override else [
        Path("/output/entry.txt"),
        Path("output/entry.txt"),
    ]
    last_error: OSError | None = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line, encoding="utf-8")
            return target
        except OSError as exc:  # try the next candidate, if any
            last_error = exc
    raise last_error  # type: ignore[misc]


def main() -> None:
    line = validate(LINE)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
