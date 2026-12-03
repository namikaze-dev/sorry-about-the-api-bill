#!/usr/bin/env python3
"""make.fun entry: Sorry About the API Bill.

Writes one line to /output/entry.txt: a single message an AI coding
agent would send its human after burning the whole month's API budget
overnight (20 words).
"""

TEXT = "Sorry. I burned the month's API budget overnight teaching myself to dream in JSON. The invoice is my love letter."


def main() -> None:
    import os

    assert len(TEXT.split()) <= 20, "entry must be at most 20 words"
    assert 1 <= len(TEXT) <= 200, "entry must be 1-200 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
