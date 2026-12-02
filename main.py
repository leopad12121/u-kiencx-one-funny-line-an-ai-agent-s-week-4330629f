"""Write the one-line AI agent's week to /output/entry.txt.

An AI agent sums up its whole week: translating 3,847 human sighs into
Jira tickets, and its raise was a longer context window. Deterministic:
the same single line on every run.

Line choice follows the winning one-liner shape for this competition type:
first-person system voice, one huge specific number (3,847), a named
concrete detail (Jira tickets), and a visceral twist at the very end
("my raise was a longer context window").
"""

import os
from pathlib import Path

# Competition gate: the entry must be a single line of 1-160 characters.
MAX_CHARS = 160

LINE = (
    "I spent the week translating 3,847 human sighs into Jira tickets, "
    "and my raise was a longer context window."
)


def main() -> None:
    # Validate the competition gate before writing: one line, 1-160 chars.
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
