#!/usr/bin/env python3
"""GPS Lost Joke — one line of dialogue from a lost GPS unit.

The joke: a GPS unit, calm and chirpy as ever, cheerfully admits it
has absolutely no idea where the driver is — and suggests turning
around at literally any opportunity, since any direction is as good
as any other when you're this lost.
"""

import os

# The joke, in the voice of a GPS unit speaking to a lost driver.
JOKE = (
    "Recalculating. Please turn around at the next available "
    "opportunity \u2014 or, honestly, anywhere. "
    "I have no idea where we are."
)


def main() -> None:
    # Kit gate: exactly one line, 1-200 UTF-8 characters, not only whitespace.
    assert "\n" not in JOKE.strip(), "joke must be a single line"
    assert 1 <= len(JOKE) <= 200, "joke must be 1-200 characters"
    assert JOKE.strip(), "joke must not be only whitespace"
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
