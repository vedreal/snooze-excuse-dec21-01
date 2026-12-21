"""Funniest One-Line Excuse for Hitting Snooze.

Writes the single-sentence entry to /output/entry.txt. Standard library
only, no network, no input.
"""

import os

LINE = (
    "Five more minutes, please — I was being chased in my dream, and "
    "if I wake up now, the monster wins on a technicality."
)


def check(line: str) -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    # Brief: one short sentence in English asking an alarm for five more
    # minutes; no links, no props. The line carries none by construction.
    assert 1 <= len(line) <= 200, len(line)
    assert line.strip() == line and line.endswith(".")
    assert line.count(".") == 1, "must stay a single sentence"
    assert line.startswith("Five more minutes")
    assert "http" not in line and "@" not in line and "/" not in line


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
