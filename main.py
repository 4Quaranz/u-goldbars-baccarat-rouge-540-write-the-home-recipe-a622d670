#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe -- make.fun entry.

Writes one short DIY recipe (1-1000 chars) for an "inspired by" recreation
of Baccarat Rouge 540 (Maison Francis Kurkdjian, 2015) from its public notes
to /output/entry.txt, where the sealed scorer reads it.

The recipe names every public note -- top saffron and jasmine; heart
amberwood and ambergris; base fir balsam, cedar, sugar cane, ambroxan and
oakmoss -- with drop proportions, the blending order, a dilution down to a
wearable strength, a four-week maceration and plain notes on wearing and
storing the finished scent. The commercial formula is proprietary; this is
an original at-home recreation built from the published note pyramid.
"""

import os

# Drop proportions per olfactory group, kept as data so the recipe text is
# built from the groups instead of one opaque string.
TOP = "2 drops saffron tincture, 2 jasmine absolute"
HEART = "3 drops amberwood, 2 ambergris tincture"
BASE = "2 fir balsam, 2 cedarwood, 1 sugar cane absolute, 2 ambroxan, 1 oakmoss"

RECIPE = (
    "Baccarat Rouge 540 at home: in a 30 ml amber bottle, steep "
    + TOP
    + " in 5 ml perfumer's alcohol. Add "
    + HEART
    + ", then "
    + BASE
    + ". Top up with perfumer's alcohol to 20 ml for an extrait, "
    "or to 30 ml for an eau de parfum. Seal and macerate 4 weeks in the "
    "dark, shaking weekly, then strain through a coffee filter. Spray "
    "once on warm skin; patch-test first. Store cool and dark."
)

# Every public note the brief names; the recipe must mention all of them.
NOTES = (
    "saffron", "jasmine",
    "amberwood", "ambergris",
    "fir balsam", "cedar", "sugar cane", "ambroxan", "oakmoss",
)


def main() -> None:
    text = RECIPE.strip()
    if not 1 <= len(text) <= 1000:
        raise SystemExit("recipe is %d chars, must be 1-1000" % len(text))
    missing = [note for note in NOTES if note.lower() not in text.lower()]
    if missing:
        raise SystemExit("recipe is missing notes: %s" % ", ".join(missing))
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote %s (%d chars)" % (path, len(text)))
    print("notes covered: %d of %d" % (len(NOTES), len(NOTES)))
    print(text)


if __name__ == "__main__":
    main()
