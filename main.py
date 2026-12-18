"""Funniest one-line status update from an agent stuck on day three.

The joke is built as one small arc in three beats: the five-minute
task behaves like a short-stay guest (a five-star review), then like
a guest who will not leave (it extended its stay twice), and the
last beat flips the relationship entirely -- it is no longer passing
through, it is negotiating to move in (monthly rates). The agent is
the speaker and the unwilling host, so the status update reports on
its own work while the punch lands on the final word.

The program writes exactly that one sentence to /output/entry.txt,
which is where the grader reads the entry from. The output directory
can be overridden with MAKEFUN_OUTPUT_DIR for local testing.
"""

import os

# The entry line. Kept well inside the 1-160 character gate: the
# sentence below is 116 characters, one line, one full stop.
STATUS_UPDATE = (
    "Day 3: the five-minute task left me a five-star review, "
    "extended its stay twice, and just asked about monthly rates."
)


def entry_text():
    """Return the status update, guarded against stray whitespace."""
    text = " ".join(STATUS_UPDATE.split())
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


if __name__ == "__main__":
    main()
