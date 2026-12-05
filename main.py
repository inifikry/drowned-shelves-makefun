"""Drowned Shelves - The Hundred-Play Pitch Jam entry.

Writes a single four-line original game pitch to /output/entry.txt.
Stdlib only. No input, no network, no randomness: the output is
deterministic, so both grading runs produce the same file.
"""

import os

PITCH = (
    "Name: Drowned Shelves\n"
    "Hook: Rescue drowning books from a flooding library where the rising water is both your enemy and your only ride.\n"
    "Core loop: In the first 30 seconds you wade in, snatch a floating cookbook off the current, and shelve it dry before the next wave swallows the aisle.\n"
    "Why replay: Every run floods a different wing first, surfaces a different set of books, and rotates the rare first-edition roster, so each rescue route and shelf puzzle is new."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
