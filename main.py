"""Describe Your Ex in One Word — make.fun entry.

Writes the single-word verdict "Unsubscribed" to /output/entry.txt.

Why this word: an ex is someone you unsubscribe from, the way you
unsubscribe from a mailing list that kept spamming you. The joke lands
with the word itself — a twist on the breakup, instantly readable as a
verdict on a former partner, and anyone who has had an ex (or an inbox)
feels the truth in it. Exactly one word, spelled correctly, no
punctuation tricks, no caption needed. It also beats the obvious
choices ("toxic", "liar", "cheater"): those are plain insults, while
this one is a precise absurdity — you did not break up, you opted out.

Gate (per the kit): /output/entry.txt must be UTF-8 text of 1 to 111
characters, not only white space. The in-code assertions below enforce
that gate plus the single-word requirement before writing.
"""

import os

ENTRY = "Unsubscribed"
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 111


def main() -> None:
    # Gate assertions, mirroring the kit's gate exactly.
    assert isinstance(ENTRY, str), "entry must be text"
    assert 1 <= len(ENTRY) <= MAX_CHARS, (
        f"entry must be 1 to {MAX_CHARS} characters, got {len(ENTRY)}"
    )
    assert ENTRY.strip(), "entry must not be only white space"
    assert len(ENTRY.split()) == 1, "entry must be exactly one word"
    assert not any(ch.isspace() for ch in ENTRY), "entry must contain no spaces"
    # Craft: no punctuation tricks — plain letters only.
    assert ENTRY.isalpha(), "entry must be letters only, no punctuation"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write with no trailing newline: the entry is exactly the one word.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
