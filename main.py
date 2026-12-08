#!/usr/bin/env python3
"""One Packet, One Genius Upgrade: black-garlic-oil finish.

Writes one vivid sentence (<=180 chars) naming the single upgrade
that lifts a packet of instant noodles toward a restaurant bowl.
"""

import os

ENTRY = (
    "Finish the bowl with a spoonful of jet-black garlic oil, "
    "its smoky ribbons swirling through the broth until every "
    "slurp tastes charred, deep and straight off a ramen counter."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
