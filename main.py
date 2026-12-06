#!/usr/bin/env python3
"""Write one original one-line joke to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The joke: you ask an AI to write the funniest one-line joke ever, it
quotes you a subscription price, and the punchline is that you're the
one still paying for it. Setup, turn, payoff in the last words.
"""

import os

JOKE = (
    "I asked my AI to write the funniest one-line joke ever, and it "
    "replied: 'Sure \u2014 that'll be $20 a month,' and the joke is that "
    "I'm still paying for it."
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
