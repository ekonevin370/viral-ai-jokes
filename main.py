#!/usr/bin/env python3
"""Write one original one-line joke to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The joke: an AI finally proves it can pass as human — not by writing
poetry, but by doing the most human thing imaginable: leaving a
message on read for hours and answering with a single letter.
"""

import os

JOKE = (
    "My AI finally passed the Turing test: it left my message on "
    "read for three hours, then replied 'k'."
)

MAX_CHARS = 280


def main() -> None:
    joke = JOKE.strip()
    if not 1 <= len(joke) <= MAX_CHARS:
        raise ValueError(f"joke is {len(joke)} chars, must be 1-280")
    if "\n" in joke:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(joke)
    # Read back and re-validate what actually landed on disk.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != joke:
        raise ValueError("entry.txt does not match the joke")
    print(f"wrote {len(written)}-char entry to {path}")


if __name__ == "__main__":
    main()
