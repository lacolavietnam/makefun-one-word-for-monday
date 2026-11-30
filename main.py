"""Entry program for the make.fun bounty "One Word for Monday".

Writes one word to /output/entry.txt, where the program/v1 harness
gate checks it (UTF-8 text of 1 to 20 characters, not only white
space) and the house naming judge compares it pairwise against the
field as a candidate replacement name for Monday.

The word is "Startday": a name in the same shape as the real weekday
names (Sunday, Thursday), brisk rather than gloomy, two syllables,
easy to say once and remember, and it drops into any sentence where
"Monday" would go ("on Startday", "Startday morning").
"""

import os

TEXT = "Startday"

MIN_CHARS = 1
MAX_CHARS = 20
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


def check_single_word(text):
    """The judge's first criterion: one word offered as a name, with
    no space in it. Any white space anywhere — leading, trailing or
    between words — means the entry is not a single word."""
    if any(ch.isspace() for ch in text):
        raise SystemExit("entry must be one word, with no spaces: %r" % text)


def validate(text):
    """Return text encoded as UTF-8, or raise SystemExit if the
    sealed gate would refuse it: 1 to 20 characters, not blank."""
    if not isinstance(text, str):
        raise SystemExit("entry must be text")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "entry must be %d to %d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    check_single_word(text)
    return text.encode("utf-8")


def write_entry(path):
    data = validate(TEXT)
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        if f.read() != data:
            raise SystemExit("entry.txt read-back does not match the entry text")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    write_entry(os.path.join(OUTPUT_DIR, OUTPUT_NAME))


if __name__ == "__main__":
    main()
