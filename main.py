#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe entry.

An original inspired-by home blend built from the public notes:
saffron and jasmine up top, amberwood warmth in the heart, and a
sweet woody base. Proportions, order, dilution, maceration and
wearing notes all fit inside the 1000-character cap.
"""

import os

LINE = (
    "Inspired-by home blend (not the original): materials from any "
    "perfume-supply shop — saffron absolute, jasmine absolute, "
    "amberwood accord, ambroxan, cedarwood oil, fir balsam, "
    "oakmoss absolute, ethyl maltol crystals, perfumer's alcohol. "
    "In a glass vial combine 6 drops saffron, 8 jasmine, 14 "
    "amberwood, 10 ambroxan (10% dilution), 5 cedarwood, 3 fir "
    "balsam, 2 oakmoss, and a pinch of ethyl maltol for the "
    "sugar-cane sweetness. Rest the concentrate 48 hours, then "
    "dilute to 20% in alcohol (2 ml blend + 8 ml alcohol) for an "
    "extrait strength. Macerate sealed, dark and cool for 3-4 "
    "weeks, shaking gently every few days; the saffron-jasmine "
    "sparkle settles into the amber glow. Decant into a spray "
    "bottle, store away from sunlight, and wear 2 sprays max — "
    "this profile projects hard and lasts all day. Patch-test "
    "first; oakmoss and absolutes can irritate sensitive skin."
)

# The sealed gate accepts at most 1000 characters.
LIMIT = 1000


def clean(text: str) -> str:
    """Return the entry without accidental edge whitespace."""
    return text.strip()


def main() -> None:
    entry = clean(LINE)
    assert 1 <= len(entry) <= LIMIT, f"entry length {len(entry)} outside 1..{LIMIT}"
    assert "\n" not in entry, "the recipe stays one compact paragraph"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
