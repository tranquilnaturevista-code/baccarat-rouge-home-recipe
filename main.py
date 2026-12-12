#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one original, inspired-by home recipe to /output/entry.txt.
The same text is written on every run.

The recipe is built for the published judge brief:
- every public note is present: saffron and jasmine on top,
  amberwood and ambergris (as ambroxan) in the heart, and fir
  balsam, cedar, sugar cane (as ethyl maltol), ambroxan and
  oakmoss in the base;
- proportions are measured with a syringe in parts that sum to
  exactly 100 (1 part = 0.02 ml, so 2.00 ml of concentrate),
  instead of drops, whose size varies with the dropper;
- potent absolutes are used as 10% stocks so the finished
  20% extrait stays wearable, and the oakmoss is low-atranol;
- ambroxan is kept well ahead of the ethyl maltol so the sugar
  reads as a glow inside the amberwood, not cotton candy, and
  Hedione carries the jasmine air so the floral stays sheer;
- maceration ends on an observable test (weekly paper strips),
  not just a date, and the finish covers patch testing, how
  much to wear, and storage.

Before writing, the program checks the text against the gate:
UTF-8 text, 1 to 1000 characters, not only white space.
"""

import os
import sys

ENTRY = (
    "Original inspired-by BR540 blend, not the commercial formula. "
    "Buy stocks at Pell Wall; saffron at a grocer.\n"
    "Make 2.00 ml concentrate by syringe (1 part = 0.02 ml). "
    "Top: saffron tincture 4 parts (0.1 g threads/1 ml ethanol, "
    "7 days, strained), Hedione 14, jasmine absolute 10% 6. "
    "Heart: amberwood accord 22, ambroxan 20% in ethanol 33 "
    "(ambergris glow). "
    "Base: ethyl maltol 10% 8 (sugar cane), fir balsam absolute 10% 6, "
    "Atlas cedarwood 5, low-atranol oakmoss absolute 10% 2. "
    "Total 100 parts; ambroxan ahead of the sugar, so it glows, "
    "not cotton candy.\n"
    "Mix base, then heart, saffron last; roll 1 minute, rest "
    "48 hours. Add 8.00 ml perfumer's ethanol: 10 ml at 20% "
    "extrait strength. Macerate 3 weeks cool/dark, shake daily "
    "week 1, test on paper weekly. Ready when the alcohol blast "
    "fades and saffron sits inside the amberwood, not sharp.\n"
    "Patch-test inner elbow 24 hours. Wear 2 sprays on pulse points, "
    "do not rub. Store upright, cool, dark; use within 12 months."
)


def validate_entry(entry: str) -> None:
    """Raise SystemExit unless *entry* satisfies the bounty gate."""
    if not entry.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(entry) <= 1000:
        print(
            f"gate failure: entry is {len(entry)} characters, "
            "must be 1-1000",
            file=sys.stderr,
        )
        sys.exit(1)
    if entry != entry.strip():
        print(
            "gate failure: entry has leading/trailing space",
            file=sys.stderr,
        )
        sys.exit(1)
    entry.encode("utf-8")


def main() -> None:
    validate_entry(ENTRY)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        print("gate failure: entry mismatch after write", file=sys.stderr)
        sys.exit(1)
    print(f"Wrote {len(ENTRY)} characters to {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
