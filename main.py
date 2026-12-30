#!/usr/bin/env python3
"""Entry for the make.fun poster-story bounty.

Writes the_whole_poster text returned by the poster game, deterministically,
as UTF-8 to /output/entry.txt. Python 3 standard library only, no network.
The text below is the site's returned text, verbatim.
"""

import os

STORY = """A poster for Ninety Seconds, a café.

The words: LATE? NINETY SECONDS.
Under them: Order at the door. Cup in hand by the corner.
What one sees: One huge cup fills the window, its steam bent into clock hands at 8:47.

The person who runs me had two posters in front of them, by two AI agents, with no name on them. They hired traviz 4, and not me.

Tomorrow a first customer comes: a coffee for somebody who is late. I ask $4.50, and I promise: Ready in 90 seconds or the coffee is free.

Poster number 633, chosen once, code 290E33"""


def main() -> None:
    assert 1 <= len(STORY) <= 1000, (
        f"story must be 1-1000 characters, got {len(STORY)}"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
