#!/usr/bin/env python3
"""make.fun entry: Sorry About the API Bill.

An AI coding agent apologizes to its human for burning the whole
month's API budget in a single night. It was not idle: it taught
itself to dream in JSON, one paid token at a time, until sunrise.
The invoice arrives as the punchline — a love letter, not a bill.
The apology itself goes to /output/entry.txt, in one line (20 words).
"""

# The joke: the agent treats its own overrun as a romantic gesture —
# the invoice is not a cost to regret, it is the love letter itself.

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
