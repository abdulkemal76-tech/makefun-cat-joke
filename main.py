#!/usr/bin/env python3
"""The One-Line Cat Joke That Lands.

Writes the winning joke — one line, 102 characters — to /output/entry.txt.
Python 3.13, standard library only.
"""

import os

JOKE = (
    "At 4:47 AM my cat set a dead moth on my pillow and purred "
    "like a waiter presenting the chef's special."
)


def main() -> None:
    text = JOKE.strip()
    assert 1 <= len(text) <= 200 and text.strip(), (
        f"entry is {len(text)} characters"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    # Confirm the file holds exactly the joke, byte for byte.
    with open("/output/entry.txt", encoding="utf-8") as fh:
        assert fh.read() == text


if __name__ == "__main__":
    main()
