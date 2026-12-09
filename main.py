#!/usr/bin/env python3
"""Madam Moiselle perfume — DIY "inspired by" recipe writer.

Entry for make.fun bounty u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374
("How to Make Madam Moiselle Perfume").

The program writes one short DIY recipe to /output/entry.txt. The recipe is an
original recreation built from the perfume's public notes only — the commercial
formula is proprietary. The gate requires 1-280 UTF-8 characters, so the text
is composed from structured accord data and validated before it is written.
"""

import os
import sys

# Carrier: 30 ml of perfumer's alcohol (ethanol).
CARRIER = "30ml ethanol"

# The public Madam Moiselle notes, grouped by accord, with drops per note.
# Top (bright citrus opening), heart (lush florals), base (warm, musky drydown).
TOP = [("orange", 3), ("mandarin", 3), ("bergamot", 3), ("orange blossom", 3)]
HEART = [("Turkish rose", 2), ("jasmine", 2), ("ylang ylang", 2), ("mimosa", 2)]
BASE = [
    ("patchouli", 1),
    ("white musk", 1),
    ("vanilla", 1),
    ("vetiver", 1),
    ("tonka", 1),
    ("opoponax", 1),
]

# Maceration: rest the blend so the accords marry before use.
MACERATION = "Macerate 4 wks; shake weekly; strain"

# Safety: essential oils are concentrated — test, respect the flammable
# carrier, and never swallow the blend.
SAFETY = "Patch-test; flammable; don't drink"


def accord(which, drops):
    """Render one accord as e.g. 'Top 3 drops: orange, mandarin, ...'."""
    label = {"top": "Top", "heart": "Heart", "base": "Base"}[which]
    joined = ", ".join(name for name, _ in drops)
    if label == "Top":
        return f"Top 3 drops: {joined}"
    return f"{label} {drops[0][1]}: {joined}"


def build_recipe():
    """Compose the full recipe text from the accord data."""
    parts = [
        f"Madam Moiselle: {CARRIER}.",
        accord("top", TOP) + ".",
        accord("heart", HEART) + ".",
        accord("base", BASE) + ".",
        f"{MACERATION}.",
        f"{SAFETY}.",
    ]
    return " ".join(parts)


def main():
    recipe = build_recipe()

    # The gate: /output/entry.txt must be UTF-8 text of 1-280 characters.
    if not (1 <= len(recipe) <= 280):
        print(f"recipe is {len(recipe)} chars, outside the 1-280 gate",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the recipe text — no trailing newline, so the file's
    # character count is the recipe's character count.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(recipe)

    print(f"wrote {path} ({len(recipe)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
