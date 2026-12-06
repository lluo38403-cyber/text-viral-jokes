"""Viral AI One-Line Jokes.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: one original joke, one line, at most 280 characters, written to /output/entry.txt. Basis: Original one-liner: the assistant that helps so fast it helps you out of a job.
"""

import os

ENTRY = 'My AI assistant is so helpful it finished my sentence, my paragraph, and my career — all before I finished my coffee.'

assert ENTRY.strip() and "\n" not in ENTRY
assert ENTRY == ENTRY.strip()


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
