#!/usr/bin/env python3
"""One line from a smart fridge at 2:09 AM, snacks all gone.

Five beats in texting voice: the exact minute, the refill demand
backed by blackmail, the secret only the fridge witnessed, the
count that raises the stakes, and the last word that turns a raid
into a portrait. Offline, deterministic, standard library only.
"""
import os
from pathlib import Path

MINUTE = "2:09"
DEMAND = "refill me or i tell her who finished her dumplings"
COUNT = "all six"
PORTRAIT = "smiling"
WORD_CAP = 15
CHAR_CAP = 100


BEATS = (MINUTE, DEMAND, COUNT, PORTRAIT)


def excuse_line() -> str:
    built = ". ".join(BEATS) + "."
    assert built.startswith(MINUTE + ".")
    assert built.endswith(PORTRAIT + ".")
    assert "her dumplings" in built
    assert built.count(". ") == len(BEATS) - 1
    return built


def check_line(candidate: str) -> str:
    if not candidate or candidate != candidate.strip():
        raise ValueError("empty or padded line")
    if "\n" in candidate or "  " in candidate:
        raise ValueError("must stay one spaced line")
    if len(candidate) > CHAR_CAP:
        raise ValueError("over the character gate")
    if len(candidate.split()) > WORD_CAP:
        raise ValueError("over the word cap")
    return candidate


validate = check_line


def main() -> None:
    final = check_line(excuse_line())
    destination = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(final + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
