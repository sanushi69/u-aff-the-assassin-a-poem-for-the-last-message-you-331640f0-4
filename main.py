#!/usr/bin/env python3
"""Write one poem about the last message never sent to /output/entry.txt.

The poem is the entry. It is written by this program, in full, with no
network and no input files: the unsent message is "Don't marry him.",
typed to a friend on her wedding day and never sent.
"""

import os

POEM = """Don't marry him.

Three words, unsent, in my drafts,
while rice fell white as snow on him,
on you, on everything that lasts.

I watched you walk the aisle in white
and held the sentence in my mouth --
a small, sharp stone, a swallowed light,
a truth that could not make it out.

The bells rang. The vows were said.
I clapped until my hands went numb.
The words I never sent are dead;
the ones I spoke were hollow things.

Don't marry him. I write it here,
too late, in ink, in open air."""


def main():
    text = POEM.strip() + "\n"
    if not (1 <= len(text.strip()) <= 1000):
        raise SystemExit(
            "gate: entry must be 1-1000 characters, got %d" % len(text.strip())
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote /output/entry.txt (%d chars)" % len(text.strip()))


if __name__ == "__main__":
    main()
