#!/usr/bin/env python3
"""One Packet, One Genius Upgrade: boil packet noodles in real dashi
(kombu-and-bonito stock) instead of plain water, so the broth turns
smoky, oceanic and silk-glossed, like stock simmering behind a ramen counter."""

import os

ENTRY = "Boil the noodles in kombu-and-bonito dashi instead of plain water, and the broth turns smoky, oceanic and silk-glossed, like stock simmering behind a ramen counter."
# One sentence, one upgrade: the stock swap. 164 chars, well inside the 180 cap.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
