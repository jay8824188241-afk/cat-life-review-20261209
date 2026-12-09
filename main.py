#!/usr/bin/env python3
"""A cat files its performance review of the human.

The review is deliberately kept as data, not generated at runtime:
determinism is part of the joke's timing, and two runs must agree
byte for byte. Before anything reaches disk the line is put through
the same checks the sealed gate applies -- UTF-8, non-blank, and
between 1 and 199 characters -- so a bad edit fails loudly here
instead of silently scoring zero later.
"""

import sys
from pathlib import Path

# Final verdict, written from the sunbeam: the human's dawn exits,
# rent money and dating life are all re-scored as service to the cat,
# and the sentence stops on the worry underneath the laugh.
REVIEW = (
    "Two stars: my human leaves at dawn to pay rent on my sunbeam, "
    "spends the surplus on toys I ignore, and dates only by my "
    "approval — superb staff, hopeless life plan."
)

DEFAULT_OUTPUT = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 199


def check_gate(text: str) -> None:
    """Raise ValueError unless *text* would pass the entry gate."""
    if not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    count = len(text)
    if not MIN_CHARS <= count <= MAX_CHARS:
        raise ValueError(f"entry has {count} characters; gate allows 1-199")
    # Round-trip through UTF-8 so an unencodable edit is caught here.
    text.encode("utf-8").decode("utf-8")


def main(argv: list[str]) -> int:
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    check_gate(REVIEW)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(REVIEW, encoding="utf-8")
    print(f"wrote {len(REVIEW)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
