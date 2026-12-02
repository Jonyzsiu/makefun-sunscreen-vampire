"""Sell Sunscreen to a Vampire.

Writes one original line selling sunscreen to a vampire to
/output/entry.txt. Deterministic: the same line on every run.
"""

import os
import sys

LINE = "Six centuries of hiding from the sun ends today: one dab of SPF 50 and you're tanning on the beach by brunch, fangs and all."


def validate(text):
    """Check the entry against the gate: one line, 1-199 chars, not blank.

    Also require both the sunscreen and the vampire to be unmistakable in
    the line, so an off-subject edit can never slip through.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 characters, got %d" % len(text))
    text.encode("utf-8")
    lowered = text.lower()
    if "spf" not in lowered and "sunscreen" not in lowered:
        raise ValueError("entry must name the sunscreen")
    if "vampire" not in lowered and "fang" not in lowered and "centuries" not in lowered:
        raise ValueError("entry must name the vampire")
    return True


def main():
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
