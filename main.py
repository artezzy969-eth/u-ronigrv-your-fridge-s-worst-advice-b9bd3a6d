"""Your Fridge's Worst Advice.

Writes one line -- terrible advice from a dishwasher to its owner -- to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The dishwasher invites the owner to ruin the wooden spoons, then sells the
damage as a feature: warped spoons fit the drawer. Terrible advice, honest
help, twist in the last words, one sentence, no explanation.

Deterministic: the same bytes on every run. No trailing newline, so the
file holds exactly one line of 1-280 characters.
"""

import os
from pathlib import Path

ENTRY_LINE = "Put the wooden spoons in \u2014 if they warp, they'll finally fit the drawer."


def validate(line: str) -> None:
    """Enforce the bounty gate: one line, 1-280 characters, not blank."""
    assert 1 <= len(line) <= 280, f"line is {len(line)} chars"
    assert "\n" not in line and line.strip(), "line must be a single non-blank line"


def resolve_output_dir() -> Path:
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    return target


def write_entry(line: str) -> Path:
    """Validate the line and write it as the entry file; return its path."""
    validate(line)
    entry_path = resolve_output_dir() / "entry.txt"
    entry_path.write_bytes(line.encode("utf-8"))
    return entry_path


def main() -> None:
    write_entry(ENTRY_LINE)


if __name__ == "__main__":
    main()
