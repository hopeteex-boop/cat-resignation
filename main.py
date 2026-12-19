#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter — make.fun entry."""

import os
import stat
from pathlib import Path

LINE = (
    "I hereby resign: management changed my food without consultation, "
    "ignored my formal complaints, and found the evidence on the rug."
)
OUTPUT_PATH = Path("/output/entry.txt")
MAX_WORDS = 25
MAX_CHARS = 200


def validate(line: str) -> None:
    assert line, "the cat always has something to say"
    assert line == line.strip(), "a formal memo is never padded"
    assert "\n" not in line and "\r" not in line, "one line on the counter"
    assert "  " not in line, "no double spaces in a resignation"
    assert line[-1] in ".!?", "end it like management would"
    assert "resign" in line, "without resigning it is just a complaint"
    assert len(line.split()) <= MAX_WORDS, f"line exceeds {MAX_WORDS} words"
    assert len(line) <= MAX_CHARS, f"line exceeds {MAX_CHARS} characters"


def main() -> None:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
