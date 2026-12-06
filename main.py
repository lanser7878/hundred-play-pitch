#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam - make.fun bounty entry.

Running this program writes a four-line pitch for an original game
(Name, Hook, Core loop, Why replay; within 120 words and 800
characters) to /output/entry.txt and prints it, as the competition's
rules require: the sealed scorer checks the file is UTF-8 text of 1
to 800 characters, then an AI judge compares pitches two at a time,
replayability first.
"""

import os

PITCH = """Name: One More Tide
Hook: You are a crab with a metal detector, looting a beach that reshuffles itself every time the tide rolls in.
Core loop: Scuttle across the sand, dig up one buried object, then choose: sell it, or wield it as a tool before the next wave hits.
Why replay: Every tide buries a new mix of treasure, tools and hazards, and your growing collection of strange finds changes what the beach can offer on the next run."""


def output_dir() -> str:
    """The competition's output directory; fall back to ./output locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output"


def main() -> None:
    lines = PITCH.split("\n")
    if len(lines) != 4 or not 1 <= len(PITCH) <= 800:
        raise ValueError("pitch must be four lines of 1-800 characters")
    if len(PITCH.split()) > 120:
        raise ValueError("pitch must stay within 120 words")
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")
    print(PITCH)


if __name__ == "__main__":
    main()
