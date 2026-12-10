"""Entry program for make.fun's SOL Tomorrow: The Sharpest One-Line Call.

It writes a single SOL/USD price call for tomorrow (Dec 11) to
/output/entry.txt: an exact level plus the one catalyst behind it.
"""

import os
import sys

ENTRY_SENTENCE = (
    "SOL closes Dec 11 at $62.80 as validators re-stake stake unlocked "
    "at the epoch boundary rather than selling, draining exchange "
    "supply and lifting spot bids."
)

MIN_LENGTH = 1
MAX_LENGTH = 160


def sentence_ok(text):
    """Check the entry against the gate: 1-160 chars, one line, non-blank."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded with whitespace")
    if len(text) < MIN_LENGTH or len(text) > MAX_LENGTH:
        raise ValueError(
            "entry must be %d-%d chars, got %d" % (MIN_LENGTH, MAX_LENGTH, len(text))
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must fit on one line")
    if "$" not in text:
        raise ValueError("a price call must name a price level")
    if "Dec 11" not in text:
        raise ValueError("a tomorrow call must name the date Dec 11")
    return text


def emit(directory):
    """Write the validated sentence as UTF-8, no trailing newline."""
    text = sentence_ok(ENTRY_SENTENCE)
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    payload = text.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    with open(target, "rb") as handle:
        if handle.read() != payload:
            raise IOError("entry.txt mismatch after write")
    return target


def main(argv=None):
    directory = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    target = emit(directory)
    print("wrote %d chars to %s" % (len(ENTRY_SENTENCE), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
