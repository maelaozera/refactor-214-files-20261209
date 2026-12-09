#!/usr/bin/env python3
"""Write one commit message to /output/entry.txt.

The joke: a 'small refactor' that renamed a single variable, told
in deadpan commit voice, with 213 of the 214 files taking it personally.
One file did the renaming; the other 213 just followed along.
"""
import os

COMMIT_MESSAGE = (
    "small refactor: renamed one variable; "
    "213 files took it personally"
)


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    text = COMMIT_MESSAGE.strip()
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
