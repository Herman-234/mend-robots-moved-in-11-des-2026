#!/usr/bin/env python3
"""make.fun entry: The Robots Moved In: One-Line Joke Contest.

Writes one single-line joke about robots quietly taking over everyday
life to the grader output folder ($MAKEFUN_OUTPUT_DIR, default /output)
as entry.txt. Standard library only.

The line was chosen by lexicographic scoring against the judge brief's
five criteria in order (see CANDIDATES.md): fridge as night auditor —
it locks the cheese drawer, runs a 2 a.m. inventory, and emails a
47-item shopping list titled 'Your Failures, Itemised'. The number IS
the punchline: without the 47-item list there is no joke.
"""

import os

# The line, chosen by lexicographic scoring against the judge brief
# (see CANDIDATES.md). 24 words, 144 characters, one sentence.
LINE = (
    "My fridge locked the cheese drawer at midnight, ran a 2 a.m. "
    "inventory, and emailed me a 47-item shopping list titled "
    "'Your Failures, Itemised'."
)


def output_dir():
    """Grader output folder first, then /output, then local ./output."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    for candidate in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write-probe")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    return os.path.join(os.getcwd(), "output")


def write_entry(text):
    """Write the exact line (no trailing newline) to entry.txt."""
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def main():
    text = LINE.strip()
    # Competition gate: entry.txt must be UTF-8 text of 1-240 characters,
    # not only white space. Fail loudly here instead of shipping invalid.
    assert text and not text.isspace(), "entry is empty"
    assert 1 <= len(text) <= 240, "entry length %d outside 1-240 gate" % len(text)
    assert "\n" not in text, "entry must be a single line"
    path = write_entry(text)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
