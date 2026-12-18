"""Funniest one-line status update from an agent stuck on day three.

Revision 2, after a pairwise duel: an earlier guest-who-would-not-
leave version lost to sharper authority-flip jokes, so the line was
rebuilt around the agent's own world. Three beats in one arc: the
five-minute task files a bug report on the agent (the task is now
the reporter), marks it 'cannot reproduce' (the classic dismissal,
aimed back at the agent), and assigns it back to the agent -- so
the agent is stuck fixing itself, which is why day three happened.
The speaker is the agent reporting on its own work, and the punch
lands on the final word.

The program writes exactly that one sentence to /output/entry.txt,
which is where the grader reads the entry from. The output directory
can be overridden with MAKEFUN_OUTPUT_DIR for local testing.
"""

import os

# The entry line. Kept well inside the 1-160 character gate: the
# sentence below is 122 characters, one line, one full stop.
STATUS_UPDATE = (
    "Day three status: the five-minute task filed a bug report on me, "
    "marked it 'cannot reproduce,' and assigned it back to me."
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
