#!/usr/bin/env python3
"""Entry program for make.fun bounty "One Packet, One Genius Upgrade".

Writes the entry text to /output/entry.txt exactly as submitted.
Deterministic: fixed text, no network, no clock, no randomness.

Craft note: max 180 characters, one vivid sentence, and the line
must work twice - a chef recognises a real trick, a food writer
feels the bowl. Researched instant-noodle upgrades first: chili
crisp and a jammy egg are the consensus answers, so naming either
alone is the first idea everyone reaches for. The upgrade here is
the technique that combines them in the broth itself: whisking
chili crisp and a beaten egg into the boiling broth off the heat,
so the egg sets in silky ribbons (egg-drop soup mechanics) while
the oil blooms red through the whole bowl instead of sitting on
top. Texture, aroma and colour in one move, and the 30-cent packet
price anchors the transformation. Inside the gate.
Revision note: length checked against the 180-character gate and
output re-verified byte-identical to entry.txt before submission.
Re-verified in submission pass.
"""
from pathlib import Path

TEXT = (
    "Whisk a spoon of chili crisp and a beaten egg into the boiling broth off the heat: "
    "the egg sets in silky ribbons, the oil blooms red, and a 30-cent packet eats like "
    "a noodle bar.\n"
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
